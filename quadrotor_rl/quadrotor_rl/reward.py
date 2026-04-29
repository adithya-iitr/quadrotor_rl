"""
reward.py — v16
================

CHANGES FROM v15
────────────────
NEW: r_accel — physical acceleration penalty (inspired by Yang et al. 2023)
  The paper (Yang et al., J. Intell. Robot. Syst. 2023) uses:
    ra = -|ax| - |ayaw|
  where ax is actual forward acceleration and ayaw is yaw angular acceleration.
  The motivation: fast UAV response to instructions causes jerking during
  unfamiliar states.  Penalising actual angular rates (not just action deltas)
  directly shapes the physical flight behaviour.

  Implementation: we penalise:
    • ||angular_velocity||  — roll/pitch/yaw rate from odometry
      High angular rate = aggressive attitude change = physically violent motion
    • ||linear_accel||      — from IMU delta_velocity
      High linear accel = aggressive thrust change = overshoot and undershoot

  This is COMPLEMENTARY to r_jerk (which penalises command-space changes).
  r_jerk teaches the policy to issue smooth commands.
  r_accel teaches the policy to avoid states where physical motion is violent,
  even if commands were technically smooth (e.g. inertia-driven overshoot).

  Both terms pass through RewardState via two new fields:
    angular_velocity: np.ndarray   (rad/s, 3-vector, from odom.angular_velocity)
    lin_acceleration: np.ndarray   (m/s², 3-vector, from imu.delta_velocity / dt)
  Either can be None (zeroed out) if the sensor data is unavailable.

TERMS
─────
r_progress    Distance-gated progress (v15 design: free near goal, penalised far)
r_direction   Velocity–goal alignment bonus
r_jerk        −jerk_scale × ‖action[t] − action[t−1]‖  (command smoothness)
r_accel       −accel_ang_scale × ‖ω‖ − accel_lin_scale × ‖a‖  (physical violence)
r_alt_hold    Altitude-hold shaping (vanishes near goal)
r_step        Constant anti-hover step penalty
r_terminal    +goal_bonus / +crash_penalty

TERMINAL CONDITIONS
───────────────────
  goal_reached    dist < goal_radius (1.0 m)
  collision       nearest_obstacle < 0.45 m  (after grace steps)
  inverted        |roll| or |pitch| > 45°
  alt_violated    alt < 0.20 m  or  alt > 8.0 m  (after grace steps)
"""

from dataclasses import dataclass, field
from typing import Dict, Tuple, Optional
import math
import numpy as np


# ════════════════════════════════════════════════════════════
# Config
# ════════════════════════════════════════════════════════════

@dataclass
class RewardConfig:
    # ── Terminal geometry ──────────────────────────────────
    goal_radius:           float = 1.00
    collision_radius:      float = 0.60   # early flag radius — ±30cm COM freedom
    actual_collision_radius: float = 0.25  # physical contact zone (drone body only)
    actual_crash_alt:        float = 0.50  # alt below this = actual crash (not min_alt)
    inversion_limit_deg:   float = 45.0
    min_alt:               float = 0.20   # terminal: below this = crash
    low_alt_threshold:     float = 1.00   # penalty zone: below this = higher penalty
    low_alt_penalty:       float = -2.0   # per-step penalty when below low_alt_threshold
    max_alt:               float = 8.0

    skip_terminal_early_steps: int = 10

    # ── Progress shaping ───────────────────────────────────
    progress_scale:     float = 80.0
    goal_norm:          float = 8.0   # 6.0→8.0

    # Distance-gated retreat multiplier (v15)
    retreat_multiplier:   float = 2.0
    retreat_free_radius:  float = 2.0   # m — no asymmetry inside this sphere

    # ── Terminal rewards ───────────────────────────────────
    goal_bonus:    float =  200.0
    crash_penalty:        float =  -90.0  # early flag penalty (LIDAR < collision_radius)
    actual_crash_penalty: float = -120.0  # physical crash penalty (overrides early flag)

    # ── Proximity bonus ────────────────────────────────────
    proximity_radius: float = 2.0   # m — bonus active inside this distance
    proximity_scale:  float = 0.5   # max bonus per step at goal edge

    # ── Step penalty ───────────────────────────────────────
    step_penalty: float = -0.15

    # ── Directional velocity bonus ─────────────────────────
    direction_scale:     float = 0.80  # 1.5→0.8
    direction_min_speed: float = 0.08
    direction_max_speed: float = 1.0

    # ── Altitude-hold shaping ──────────────────────────────
    alt_hold_scale: float = 1.0   # 3.0→1.0

    # ── Proximity bonus ────────────────────────────────────
    proximity_radius: float = 2.0
    proximity_bonus:  float = 0.5

    # ── Command-space jerk penalty ─────────────────────────
    jerk_scale: float = 0.10

    # ── Physical acceleration penalty (v16 NEW) ────────────
    # Penalises actual angular rates and linear accelerations.
    # These are independent of the commanded action — they capture
    # inertia-driven overshoot and violent attitude changes.
    #
    # accel_ang_scale: penalty per rad/s of angular rate.
    #   Typical hover: ||ω|| ≈ 0.1–0.3 rad/s → penalty ≈ 0.01–0.03/step
    #   Aggressive flip/dive: ||ω|| ≈ 2–5 rad/s → penalty ≈ 0.2–0.5/step
    accel_ang_scale: float = 0.08

    # accel_lin_scale: penalty per m/s² of linear acceleration.
    #   Gravity (~9.8 m/s²) is always present but approximately constant
    #   during level flight → baseline penalty ≈ 0.08.  A sudden thrust
    #   spike (+5 m/s² above gravity) adds ≈ 0.4 extra.
    #   We subtract the gravity baseline before applying the penalty so
    #   steady hover is not penalised. (See compute_reward for details.)
    accel_lin_scale: float = 0.02   # 0.04→0.02


# ════════════════════════════════════════════════════════════
# State dataclass
# ════════════════════════════════════════════════════════════

@dataclass
class RewardState:
    position:         np.ndarray          # ENU [east, north, up]  m
    velocity:         np.ndarray          # ENU [east, north, up]  m/s
    goal:             np.ndarray          # ENU [east, north, up]  m
    nearest_obstacle: float               # m
    action:           np.ndarray          # [-1, 1]^4
    prev_action:      np.ndarray
    prev_dist:        Optional[float]     # None on first step
    step:             int
    roll:             float               # rad
    pitch:            float               # rad
    takeoff_alt:      float = 2.0         # m

    # v16: physical motion data for acceleration penalty
    # Pass np.zeros(3) if not available — term will be zero.
    angular_velocity: np.ndarray = None   # rad/s, body frame (from odom)
    lin_acceleration: np.ndarray = None   # m/s², ENU (from imu.delta_velocity/dt)

    def __post_init__(self):
        if self.angular_velocity is None:
            self.angular_velocity = np.zeros(3, dtype=np.float32)
        if self.lin_acceleration is None:
            self.lin_acceleration = np.zeros(3, dtype=np.float32)


# ════════════════════════════════════════════════════════════
# Main reward function
# ════════════════════════════════════════════════════════════

def compute_reward(s: RewardState,
                   cfg: RewardConfig
                   ) -> Tuple[float, bool, Dict[str, float]]:

    dist      = float(np.linalg.norm(s.goal - s.position))
    alt       = float(s.position[2])
    limit_rad = math.radians(cfg.inversion_limit_deg)

    # ── 1. Progress (distance-gated retreat, v15) ────────────
    r_progress = 0.0
    if s.prev_dist is not None:
        delta = s.prev_dist - dist
        if delta >= 0.0:
            r_progress = cfg.progress_scale * delta / cfg.goal_norm
        else:
            # Blend: retreat_multiplier=1.0 near goal, full multiplier far
            blend = min(
                max(dist - cfg.retreat_free_radius, 0.0) /
                max(cfg.goal_norm - cfg.retreat_free_radius, 1e-6),
                1.0)
            effective_mult = 1.0 + (cfg.retreat_multiplier - 1.0) * blend
            r_progress = (cfg.progress_scale * delta / cfg.goal_norm
                          * effective_mult)

    # ── 2. Directional velocity bonus ────────────────────────
    r_direction = 0.0
    vel_2d = s.velocity[:2]
    spd_2d = float(np.linalg.norm(vel_2d))
    if spd_2d > cfg.direction_min_speed:
        g_2d   = (s.goal - s.position)[:2]
        g_norm = float(np.linalg.norm(g_2d))
        if g_norm > 1e-6:
            v_proj = float(np.dot(vel_2d, g_2d)) / g_norm
            if v_proj > 0.0:
                frac        = min(v_proj / cfg.direction_max_speed, 1.0)
                r_direction = cfg.direction_scale * frac

    # ── 2b. Proximity bonus (inside proximity_radius of goal) ──
    # Strengthens gradient signal during final approach.
    # Scales from 0 at proximity_radius to proximity_scale at goal edge.
    r_proximity = 0.0
    if dist < cfg.proximity_radius:
        frac        = 1.0 - (dist / cfg.proximity_radius)
        r_proximity = cfg.proximity_scale * frac

    # ── 3. Command-space jerk penalty ────────────────────────
    jerk   = float(np.linalg.norm(s.action - s.prev_action))
    r_jerk = -cfg.jerk_scale * jerk

    # ── 4. Physical acceleration penalty (v16) ────────────────
    # Angular rate penalty: directly penalises aggressive attitude changes.
    # ||ω|| is the Euclidean norm of the body angular velocity vector.
    ang_rate_norm = float(np.linalg.norm(s.angular_velocity))

    # Linear acceleration penalty: we subtract 9.81 m/s² (gravity, always
    # present in the NED z-axis of the IMU) before computing the norm so
    # that steady hover at constant altitude does not accumulate penalty.
    # Any excess above gravity baseline represents thrust transients.
    lin_acc  = s.lin_acceleration.copy().astype(np.float64)
    # Subtract gravity magnitude from the vertical component
    # (ENU: z is up, so gravity counteracts upward acceleration)
    lin_acc[2] = max(abs(lin_acc[2]) - 9.81, 0.0)
    lin_acc_norm = min(float(np.linalg.norm(lin_acc)), 20.0)

    r_accel = (-cfg.accel_ang_scale * ang_rate_norm
               -cfg.accel_lin_scale * lin_acc_norm)

    # ── 5. Altitude-hold shaping ─────────────────────────────
    alt_error   = abs(alt - s.takeoff_alt)
    dist_weight = min(dist / cfg.goal_norm, 1.0)
    r_alt_hold  = -cfg.alt_hold_scale * alt_error * dist_weight

    # ── 5c. Proximity bonus (inside 2m of goal) ──────────
    r_proximity = 0.0
    if dist < cfg.proximity_radius:
        r_proximity = cfg.proximity_bonus * (1.0 - dist / cfg.proximity_radius)

    # ── 5b. Low altitude penalty (below 1.0m, above actual_crash_alt) ──
    # Does not terminate the episode — just penalises strongly per step
    # to discourage the drone from flying under obstacles.
    r_low_alt = 0.0
    if alt < cfg.low_alt_threshold and alt >= cfg.actual_crash_alt:
        r_low_alt = cfg.low_alt_penalty

    # ── 6. Step penalty ───────────────────────────────────────
    r_step = cfg.step_penalty

    # ── 7. Terminal conditions ────────────────────────────────
    goal_reached = dist < cfg.goal_radius

    # Two-tier crash detection:
    # Early flag  — LIDAR < collision_radius (0.60m): -90 penalty
    # Actual crash — LIDAR < actual_collision_radius (0.25m)
    #                OR alt < actual_crash_alt (0.50m): -120 penalty (overrides)
    early_collision = (
        s.step > cfg.skip_terminal_early_steps and
        s.nearest_obstacle < cfg.collision_radius
    )
    actual_crash = (
        s.step > cfg.skip_terminal_early_steps and
        (s.nearest_obstacle < cfg.actual_collision_radius or
         alt < cfg.actual_crash_alt)
    )
    collision = early_collision or actual_crash

    inverted = (
        abs(s.roll)  > limit_rad or
        abs(s.pitch) > limit_rad
    )

    # alt_violated uses min_alt (0.20m) and max_alt (8.0m) for reward shaping only.
    # actual_crash_alt (0.50m) is the crash detection threshold handled above.
    alt_violated = (
        s.step > cfg.skip_terminal_early_steps and
        (alt < cfg.min_alt or alt > cfg.max_alt)
    )

    done = goal_reached or collision or inverted or alt_violated

    # ── 8. Terminal reward ────────────────────────────────────
    r_terminal = 0.0
    if goal_reached:
        r_terminal = cfg.goal_bonus
    elif actual_crash:
        # Physical crash — overrides early flag penalty
        r_terminal = cfg.actual_crash_penalty
    elif early_collision or inverted or alt_violated:
        # Early flag or attitude/altitude violation
        r_terminal = cfg.crash_penalty

    # ── Total ─────────────────────────────────────────────────
    total = (r_progress + r_direction + r_jerk + r_accel
             + r_alt_hold + r_low_alt + r_proximity + r_step + r_terminal)

    info: Dict[str, float] = {
        'r_progress':  r_progress,
        'r_direction': r_direction,
        'r_proximity': r_proximity,
        'r_jerk':      r_jerk,
        'r_accel':     r_accel,
        'r_alt_hold':  r_alt_hold,
        'r_low_alt':   r_low_alt,
        'r_proximity': r_proximity,
        'r_step':      r_step,
        'r_terminal':  r_terminal,
        'dist':        dist,
        'alt':         alt,
        'min_obs':     s.nearest_obstacle,
    }

    if goal_reached:     info['goal_reached']    = 1.0
    if early_collision:  info['early_collision'] = 1.0
    if actual_crash:     info['actual_crash']    = 1.0
    if collision:        info['collision']       = 1.0
    if inverted:     info['inverted']      = 1.0
    if alt_violated: info['alt_violation'] = 1.0

    return float(total), bool(done), info
