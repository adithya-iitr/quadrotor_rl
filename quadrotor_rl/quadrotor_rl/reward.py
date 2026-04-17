"""
reward.py  –  Modular reward functions for QuadrotorEnv
========================================================
Each component is a standalone function so you can mix-and-match,
tune weights, or swap entire strategies without touching env.py.

Usage (inside env.py or directly):
    from quadrotor_rl.reward import RewardConfig, compute_reward
    cfg    = RewardConfig()
    reward, breakdown = compute_reward(state, cfg)
"""

from dataclasses import dataclass, field
from typing import Dict, Tuple
import math
import numpy as np


# ──────────────────────────────────────────────
# Configuration dataclass (easy to serialise to YAML/JSON)
# ──────────────────────────────────────────────

@dataclass
class RewardConfig:
    # Progress
    progress_scale:       float = 2.0    # reward per metre closer to goal

    # Goal bonus
    goal_bonus:           float = 100.0
    goal_radius:          float = 0.4    # metres

    # Collision
    collision_penalty:    float = -100.0
    collision_radius:     float = 0.25   # metres (minimum LiDAR range)

    # Proximity soft penalty
    proximity_threshold:  float = 1.5    # metres – start penalising below this
    proximity_scale:      float = 0.5    # multiplied by (1 - range/threshold)

    # Altitude
    min_alt:              float = 0.3    # metres
    max_alt:              float = 15.0
    alt_penalty:          float = -5.0

    # Action smoothness
    smoothness_scale:     float = -0.05  # penalise large action deltas
    max_action_delta:     float = 0.4    # normalise deltas against this

    # Heading alignment
    heading_scale:        float = 0.3    # bonus for facing the goal

    # Time cost
    time_penalty:         float = -0.01  # per step

    # Velocity bonus (reward moving fast toward goal)
    velocity_scale:       float = 0.5


# ──────────────────────────────────────────────
# Individual reward components
# ──────────────────────────────────────────────

def r_progress(dist: float, prev_dist: float, scale: float) -> float:
    """Reward proportional to distance reduction toward goal."""
    if prev_dist is None:
        return 0.0
    delta = prev_dist - dist
    return scale * delta


def r_goal_reached(dist: float, bonus: float, radius: float) -> Tuple[float, bool]:
    """Large bonus + done flag when within goal radius."""
    reached = dist < radius
    return (bonus if reached else 0.0), reached


def r_collision(min_lidar_range: float,
                penalty: float,
                threshold: float) -> Tuple[float, bool]:
    """Hard penalty + done flag when LiDAR minimum is below threshold."""
    hit = min_lidar_range < threshold
    return (penalty if hit else 0.0), hit


def r_proximity(min_lidar_range: float,
                threshold: float,
                scale: float) -> float:
    """Soft, graduated penalty as the vehicle approaches obstacles."""
    if min_lidar_range >= threshold:
        return 0.0
    return -scale * (1.0 - min_lidar_range / threshold)


def r_altitude(alt: float,
               min_alt: float,
               max_alt: float,
               penalty: float) -> Tuple[float, bool]:
    """Penalty + done flag for altitude violations."""
    violated = alt < min_alt or alt > max_alt
    return (penalty if violated else 0.0), violated


def r_smoothness(action: np.ndarray,
                 prev_action: np.ndarray,
                 scale: float,
                 max_delta: float) -> float:
    """Penalise sudden large changes in action commands."""
    if prev_action is None:
        return 0.0
    delta = np.abs(action - prev_action)
    normalised = np.clip(delta / max_delta, 0.0, 1.0).mean()
    return scale * normalised


def r_heading(heading_error_rad: float, scale: float) -> float:
    """Bonus for facing the goal direction. Max reward at 0 error."""
    alignment = math.cos(heading_error_rad)   # 1.0 = perfect, -1.0 = opposite
    return scale * max(0.0, alignment)


def r_velocity_toward_goal(velocity: np.ndarray,
                            goal_direction: np.ndarray,
                            scale: float) -> float:
    """Reward component for velocity aligned with goal direction."""
    speed = np.linalg.norm(velocity)
    if speed < 1e-4:
        return 0.0
    dir_norm = goal_direction / (np.linalg.norm(goal_direction) + 1e-8)
    vel_norm = velocity / speed
    alignment = float(np.dot(vel_norm, dir_norm))
    return scale * max(0.0, alignment) * min(speed, 3.0) / 3.0


def r_time(penalty: float) -> float:
    return penalty


# ──────────────────────────────────────────────
# Aggregated compute_reward
# ──────────────────────────────────────────────

@dataclass
class RewardState:
    """Everything compute_reward needs; passed from env.py."""
    position:        np.ndarray          # [x, y, z] ENU metres
    velocity:        np.ndarray          # [vx, vy, vz] m/s
    goal:            np.ndarray          # [x, y, z] ENU metres
    lidar_ranges:    np.ndarray          # raw range array in metres
    action:          np.ndarray          # current action [-1,1]^4
    prev_action:     np.ndarray          # previous action (for smoothness)
    prev_dist:       float               # distance to goal at previous step
    heading_error:   float               # radians


def compute_reward(s: RewardState,
                   cfg: RewardConfig) -> Tuple[float, bool, bool, bool, Dict[str, float]]:
    """
    Returns
    -------
    total_reward    : float
    done            : bool  (episode should end)
    goal_reached    : bool
    collision       : bool
    breakdown       : dict  (component → value, for logging)
    """
    dist      = float(np.linalg.norm(s.goal - s.position))
    alt       = float(s.position[2])
    min_range = float(np.min(s.lidar_ranges[s.lidar_ranges > 0.05])
                      if np.any(s.lidar_ranges > 0.05) else cfg.collision_radius + 1.0)

    goal_dir  = (s.goal - s.position).copy()
    goal_dir[2] = 0.0   # only care about horizontal alignment for heading

    done = False

    # --- components ---
    rw_progress  = r_progress(dist, s.prev_dist, cfg.progress_scale)
    rw_goal, goal_reached = r_goal_reached(dist, cfg.goal_bonus, cfg.goal_radius)
    rw_coll, collision    = r_collision(min_range, cfg.collision_penalty, cfg.collision_radius)
    rw_prox      = r_proximity(min_range, cfg.proximity_threshold, cfg.proximity_scale)
    rw_alt, alt_violated  = r_altitude(alt, cfg.min_alt, cfg.max_alt, cfg.alt_penalty)
    rw_smooth    = r_smoothness(s.action, s.prev_action, cfg.smoothness_scale, cfg.max_action_delta)
    rw_heading   = r_heading(s.heading_error, cfg.heading_scale)
    rw_vel       = r_velocity_toward_goal(s.velocity[:3], goal_dir, cfg.velocity_scale)
    rw_time      = r_time(cfg.time_penalty)

    total = (rw_progress + rw_goal + rw_coll + rw_prox +
             rw_alt + rw_smooth + rw_heading + rw_vel + rw_time)

    done = goal_reached or collision or alt_violated

    breakdown = {
        'progress':   rw_progress,
        'goal':       rw_goal,
        'collision':  rw_coll,
        'proximity':  rw_prox,
        'altitude':   rw_alt,
        'smoothness': rw_smooth,
        'heading':    rw_heading,
        'velocity':   rw_vel,
        'time':       rw_time,
        'total':      total,
        'dist_to_goal': dist,
    }

    return total, done, goal_reached, collision, breakdown
