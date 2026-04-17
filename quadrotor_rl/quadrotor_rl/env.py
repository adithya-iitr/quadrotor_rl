"""
env.py  —  QuadrotorEnv  (stable velocity control)
====================================================
Fixes applied in this version
------------------------------
1. Takeoff uses position setpoint (x=0,y=0,z=TAKEOFF_ALT) with matching
   OffboardControlMode(position=True). Previous version sent position
   setpoints but heartbeat said velocity=True — PX4 ignored them.

2. After takeoff, switch heartbeat to velocity=True for RL control phase.
   The two phases use different heartbeat modes.

3. RL action scaling: max ±1.5 m/s horizontal, ±0.8 m/s vertical.
   Untrained SAC outputs random Gaussians — small scaling prevents
   the drone from immediately tumbling.

4. MIN_ALT tightened to 0.15m so early episodes don't terminate
   the instant the drone wobbles slightly.

5. Altitude shown in every episode log line so you can watch it improve.

6. Episode termination grace period extended to 30 steps.

Observation (391-dim) — unchanged from previous version.
Action (4-dim, [-1,1]):
  [0] vx  → ±1.5 m/s ENU
  [1] vy  → ±1.5 m/s ENU
  [2] vz  → ±0.8 m/s ENU
  [3] yaw → ±0.8 rad/s
"""

import time
import math
import threading
from typing import Optional, Tuple, Dict, Any

import numpy as np
import gymnasium as gym
from gymnasium import spaces

import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy, HistoryPolicy, DurabilityPolicy

from px4_msgs.msg import (
    VehicleOdometry, VehicleImu,
    OffboardControlMode, VehicleCommand,
    TrajectorySetpoint, VehicleLandDetected,
    VehicleControlMode,
)
from sensor_msgs.msg import LaserScan
from quadrotor_rl_msgs.msg import Action, Reward

# ─────────────────────────────────────────────────────────────
# Constants
# ─────────────────────────────────────────────────────────────
LIDAR_RAYS      = 360
MAX_LIDAR_RANGE = 12.0
MAX_EP_STEPS    = 1500
GOAL_RADIUS     = 0.5
COLLISION_RANGE = 0.3
PROX_WARN       = 1.8
MAX_ALT         = 10.0
MIN_ALT         = 0.15      # relaxed so early wobble doesn't end episode
GOAL_NORM       = 15.0

# Action scaling — keep small so untrained policy doesn't immediately crash
MAX_VXY         = 1.5       # m/s horizontal
MAX_VZ          = 0.8       # m/s vertical
MAX_YAW         = 0.8       # rad/s

TAKEOFF_ALT     = 2.0       # m ENU
TAKEOFF_TIMEOUT = 25.0      # s
WARMUP_COUNT    = 100       # setpoints before ARM (~2s at 50Hz)

OBS_DIM = 3+4+3+3+3+LIDAR_RAYS+3+1+1+4+6   # 391
ACT_DIM = 4

PX4_QOS = QoSProfile(
    reliability=ReliabilityPolicy.BEST_EFFORT,
    durability=DurabilityPolicy.VOLATILE,
    history=HistoryPolicy.KEEP_LAST,
    depth=1,
)

LIDAR_TOPIC = (
    '/world/default/model/x500_depth_0'
    '/link/link/sensor/lidar_2d_v2/scan'
)


# ─────────────────────────────────────────────────────────────
# ROS 2 node
# ─────────────────────────────────────────────────────────────

class QuadrotorRLNode(Node):

    def __init__(self):
        super().__init__('quadrotor_rl_env_node')
        self._lock = threading.Lock()

        self.odom:           Optional[VehicleOdometry] = None
        self.imu:            Optional[VehicleImu]      = None
        self.lidar:          Optional[LaserScan]       = None
        self.land_detected:  bool                      = False
        self.offboard_active: bool                     = False

        # ── subscribers ──────────────────────────────────────
        self.create_subscription(VehicleOdometry,
            '/fmu/out/vehicle_odometry',      self._odom_cb,  PX4_QOS)
        self.create_subscription(VehicleImu,
            '/fmu/out/vehicle_imu',           self._imu_cb,   PX4_QOS)
        self.create_subscription(LaserScan,
            LIDAR_TOPIC,                      self._lidar_cb, 10)
        self.create_subscription(VehicleLandDetected,
            '/fmu/out/vehicle_land_detected', self._land_cb,  PX4_QOS)
        self.create_subscription(VehicleControlMode,
            '/fmu/out/vehicle_control_mode',  self._ctrl_cb,  PX4_QOS)

        # ── publishers ───────────────────────────────────────
        self.offboard_pub = self.create_publisher(
            OffboardControlMode, '/fmu/in/offboard_control_mode', PX4_QOS)
        self.setpoint_pub = self.create_publisher(
            TrajectorySetpoint,  '/fmu/in/trajectory_setpoint',   PX4_QOS)
        self.cmd_pub      = self.create_publisher(
            VehicleCommand,      '/fmu/in/vehicle_command',        PX4_QOS)
        self.action_pub   = self.create_publisher(Action, '/rl/action', 10)
        self.reward_pub   = self.create_publisher(Reward, '/rl/reward', 10)

        self.get_logger().info('QuadrotorRLNode ready')

    # ── callbacks ────────────────────────────────────────────

    def _odom_cb(self, msg):
        with self._lock: self.odom = msg

    def _imu_cb(self, msg):
        with self._lock: self.imu = msg

    def _lidar_cb(self, msg):
        with self._lock: self.lidar = msg

    def _land_cb(self, msg):
        with self._lock: self.land_detected = msg.landed

    def _ctrl_cb(self, msg):
        with self._lock:
            self.offboard_active = msg.flag_control_offboard_enabled

    # ── PX4 helpers ──────────────────────────────────────────

    def _ts(self): return int(time.time() * 1e6)

    def heartbeat_position(self):
        """Use during takeoff phase — position setpoints."""
        msg = OffboardControlMode()
        msg.timestamp = self._ts()
        msg.position  = True
        msg.velocity  = False
        msg.acceleration = msg.attitude = msg.body_rate = False
        self.offboard_pub.publish(msg)

    def heartbeat_velocity(self):
        """Use during RL control phase — velocity setpoints."""
        msg = OffboardControlMode()
        msg.timestamp = self._ts()
        msg.position  = False
        msg.velocity  = True
        msg.acceleration = msg.attitude = msg.body_rate = False
        self.offboard_pub.publish(msg)

    def send_position_setpoint(self, x_enu: float, y_enu: float,
                                z_enu: float, yaw: float = 0.0):
        """
        Position setpoint in ENU → converted to NED for PX4.
        Use during takeoff and hover stabilisation.
        """
        nan = float('nan')
        msg = TrajectorySetpoint()
        msg.timestamp    = self._ts()
        msg.position     = [float(y_enu), float(x_enu), float(-z_enu)]
        msg.velocity     = [nan, nan, nan]
        msg.acceleration = [nan, nan, nan]
        msg.yaw          = float(yaw)
        msg.yawspeed     = nan
        self.setpoint_pub.publish(msg)

    def send_velocity_setpoint(self, vx_enu: float, vy_enu: float,
                                vz_enu: float, yaw_rate: float):
        """
        Velocity setpoint in ENU → converted to NED for PX4.
        Use during RL control phase.
        NED: x=north=ENU_y, y=east=ENU_x, z=down=-ENU_z
        """
        nan = float('nan')
        msg = TrajectorySetpoint()
        msg.timestamp    = self._ts()
        msg.position     = [nan, nan, nan]
        msg.velocity     = [float(vy_enu), float(vx_enu), float(-vz_enu)]
        msg.acceleration = [nan, nan, nan]
        msg.yaw          = nan
        msg.yawspeed     = float(yaw_rate)
        self.setpoint_pub.publish(msg)

    def send_vehicle_cmd(self, command: int, p1=0.0, p2=0.0):
        msg = VehicleCommand()
        msg.timestamp        = self._ts()
        msg.command          = command
        msg.param1           = float(p1)
        msg.param2           = float(p2)
        msg.target_system    = 1
        msg.target_component = 1
        msg.source_system    = 1
        msg.source_component = 1
        msg.from_external    = True
        self.cmd_pub.publish(msg)

    def arm(self):
        self.send_vehicle_cmd(
            VehicleCommand.VEHICLE_CMD_COMPONENT_ARM_DISARM, p1=1.0)
        self.get_logger().info('ARM sent')

    def disarm(self):
        try:
            self.send_vehicle_cmd(
                VehicleCommand.VEHICLE_CMD_COMPONENT_ARM_DISARM, p1=0.0)
            self.get_logger().info('DISARM sent')
        except Exception:
            pass

    def set_offboard_mode(self):
        self.send_vehicle_cmd(
            VehicleCommand.VEHICLE_CMD_DO_SET_MODE, p1=1.0, p2=6.0)
        self.get_logger().info('OFFBOARD requested')

    def get_alt(self) -> Optional[float]:
        with self._lock:
            odom = self.odom
        return float(-odom.position[2]) if odom is not None else None

    def publish_action_debug(self, action: np.ndarray):
        msg = Action()
        msg.use_attitude_mode = False
        msg.roll_cmd      = float(action[0])
        msg.pitch_cmd     = float(action[1])
        msg.thrust_cmd    = float(action[2])
        msg.yaw_rate_cmd  = float(action[3])
        self.action_pub.publish(msg)

    def spin_once(self, timeout=0.02):
        rclpy.spin_once(self, timeout_sec=timeout)


# ─────────────────────────────────────────────────────────────
# Observation builder
# ─────────────────────────────────────────────────────────────

def build_observation(odom, imu, lidar,
                      goal: np.ndarray,
                      last_action: np.ndarray) -> np.ndarray:
    obs = np.zeros(OBS_DIM, dtype=np.float32)

    if odom is not None:
        obs[0] =  odom.position[1]
        obs[1] =  odom.position[0]
        obs[2] = -odom.position[2]
        obs[3:7]   = odom.q
        obs[7]     =  odom.velocity[1]
        obs[8]     =  odom.velocity[0]
        obs[9]     = -odom.velocity[2]
        obs[10:13] = odom.angular_velocity

    if imu is not None:
        obs[13:16] = imu.delta_velocity

    if lidar is not None:
        r = np.array(lidar.ranges, dtype=np.float32)
        r = np.where(np.isfinite(r) & (r > 0.01), r, MAX_LIDAR_RANGE)
        r = np.clip(r, 0.0, MAX_LIDAR_RANGE) / MAX_LIDAR_RANGE
        n = min(len(r), LIDAR_RAYS)
        obs[16:16+n] = r[:n]

    if odom is not None:
        pos   = np.array([odom.position[1], odom.position[0],
                         -odom.position[2]], dtype=np.float32)
        delta = goal - pos
        dist  = float(np.linalg.norm(delta))
        obs[376:379] = delta / (dist + 1e-6)
        obs[379]     = min(dist / GOAL_NORM, 1.0)

        vel2d = np.array([odom.velocity[1], odom.velocity[0]], dtype=np.float32)
        g2d   = delta[:2]
        spd2d = float(np.linalg.norm(vel2d))
        if spd2d > 0.1:
            cross    = g2d[0]*vel2d[1] - g2d[1]*vel2d[0]
            dot      = g2d[0]*vel2d[0] + g2d[1]*vel2d[1]
            obs[380] = math.atan2(cross, dot) / math.pi
        else:
            obs[380] = 0.0

    obs[381:385] = last_action

    if odom is not None:
        alt     = -odom.position[2]
        spd_h   = math.sqrt(odom.velocity[0]**2 + odom.velocity[1]**2)
        spd_v   = abs(odom.velocity[2])
        q       = odom.q
        roll_a  = math.atan2(2*(q[0]*q[1]+q[2]*q[3]),
                              1-2*(q[1]**2+q[2]**2))
        pitch_a = math.asin(max(-1.0, min(1.0,
                                2*(q[0]*q[2]-q[3]*q[1]))))
        obs[385] = min(spd_h  / 5.0,    1.0)
        obs[386] = min(spd_v  / 3.0,    1.0)
        obs[387] = min(max(alt, 0.0) / MAX_ALT, 1.0)
        obs[388] = roll_a  / math.pi
        obs[389] = pitch_a / math.pi

    return obs


# ─────────────────────────────────────────────────────────────
# Reward calculator
# ─────────────────────────────────────────────────────────────

def compute_reward(pos_enu, vel_enu, goal, lidar_raw,
                   prev_dist, step, action, prev_action):
    dist = float(np.linalg.norm(goal - pos_enu))
    alt  = float(pos_enu[2])
    done = False
    info = {}

    r_progress  = 8.0 * (prev_dist - dist) if prev_dist is not None else 0.0

    r_goal = 0.0
    if dist < GOAL_RADIUS:
        r_goal = 200.0
        done   = True
        info['goal_reached'] = 1.0

    # collision — skip first 30 steps
    r_collision = 0.0
    if lidar_raw is not None and step > 30:
        valid = lidar_raw[np.isfinite(lidar_raw) & (lidar_raw > 0.05)]
        min_r = float(valid.min()) if len(valid) > 0 else MAX_LIDAR_RANGE
        if min_r < COLLISION_RANGE:
            r_collision = -150.0
            done = True
            info['collision'] = 1.0

    r_prox = 0.0
    if lidar_raw is not None:
        valid = lidar_raw[np.isfinite(lidar_raw) & (lidar_raw > 0.05)]
        min_r = float(valid.min()) if len(valid) > 0 else MAX_LIDAR_RANGE
        if min_r < PROX_WARN:
            r_prox = -1.5 * (1.0 - min_r / PROX_WARN) ** 2

    # altitude violation — skip first 30 steps
    r_alt = 0.0
    if step > 30 and (alt > MAX_ALT or alt < MIN_ALT):
        r_alt = -10.0
        done  = True
        info['alt_violation'] = 1.0

    r_smooth = -0.05 * float(np.mean(np.abs(action - prev_action)))

    r_heading = 0.0
    spd2d = float(np.linalg.norm(vel_enu[:2]))
    if spd2d > 0.2:
        g2d   = (goal - pos_enu)[:2]
        cos_a = float(np.dot(g2d, vel_enu[:2]) /
                      (np.linalg.norm(g2d) * spd2d + 1e-8))
        r_heading = 1.0 * max(0.0, cos_a)

    r_time  = -0.02
    total   = (r_progress + r_goal + r_collision + r_prox +
               r_alt + r_smooth + r_heading + r_time)

    info.update({
        'r_progress': r_progress, 'r_goal': r_goal,
        'r_collision': r_collision, 'r_prox': r_prox,
        'r_alt': r_alt, 'r_smooth': r_smooth,
        'r_heading': r_heading, 'r_time': r_time,
        'dist': dist, 'alt': alt,
    })
    return total, done, info


# ─────────────────────────────────────────────────────────────
# Gymnasium Environment
# ─────────────────────────────────────────────────────────────

class QuadrotorEnv(gym.Env):
    """
    Episode lifecycle
    -----------------
    reset()
      Phase 1 — Warmup (position mode heartbeat)
        Stream WARMUP_COUNT position setpoints at [0,0,0] so PX4
        has a prior stream before accepting OFFBOARD mode switch.

      Phase 2 — ARM + OFFBOARD
        ARM → wait 0.5s → OFFBOARD mode command
        Poll vehicle_control_mode until offboard_active=True (5s max)

      Phase 3 — Takeoff (position mode heartbeat)
        Send position setpoint [0, 0, TAKEOFF_ALT] continuously until
        alt >= TAKEOFF_ALT - 0.15m or TAKEOFF_TIMEOUT expires.
        heartbeat says position=True to match setpoint type.

      Phase 4 — Stabilise hover (position mode heartbeat)
        Hold [0, 0, TAKEOFF_ALT] for 2s so oscillations settle.

      Phase 5 — Switch to velocity mode (velocity mode heartbeat)
        Change heartbeat to velocity=True.
        RL control begins from here.

    step(action)
      heartbeat_velocity() + send_velocity_setpoint()
      Spin 4 ROS callbacks
      Build 391-dim observation
      Compute reward
    """

    metadata = {'render_modes': ['human']}

    def __init__(self, goal=(5.0, 0.0, 2.0), render_mode=None):
        super().__init__()
        self.goal = np.array(goal, dtype=np.float32)

        self.observation_space = spaces.Box(
            low=-np.inf, high=np.inf, shape=(OBS_DIM,), dtype=np.float32)
        self.action_space = spaces.Box(
            low=-1.0, high=1.0, shape=(ACT_DIM,), dtype=np.float32)

        if not rclpy.ok():
            rclpy.init()
        self._node = QuadrotorRLNode()

        self._step        = 0
        self._ep_done     = False
        self._prev_dist:  Optional[float] = None
        self._prev_action = np.zeros(ACT_DIM, dtype=np.float32)
        self._armed       = False

    def _spin(self, n=4):
        for _ in range(n):
            self._node.spin_once()

    def _wait_sensors(self, timeout=20.0) -> bool:
        t0, last_log = time.time(), time.time()
        while time.time() - t0 < timeout:
            self._spin(10)
            with self._node._lock:
                has_odom  = self._node.odom  is not None
                has_lidar = self._node.lidar is not None
            if has_odom and has_lidar:
                alt = self._node.get_alt()
                self._node.get_logger().info(
                    f'Sensors ready — current alt={alt:.3f}m ENU '
                    f'(NED z={-alt:.3f}m)')
                return True
            if time.time() - last_log > 3.0:
                self._node.get_logger().warn(
                    f'Waiting sensors: odom={has_odom} lidar={has_lidar}')
                last_log = time.time()
        self._node.get_logger().error(
            'Sensor timeout — is micro-agent running?')
        return False

    def _wait_offboard(self, timeout=5.0) -> bool:
        t0 = time.time()
        while time.time() - t0 < timeout:
            self._spin(4)
            # keep streaming during wait so PX4 doesn't drop mode
            self._node.heartbeat_position()
            self._node.send_position_setpoint(0.0, 0.0, 0.0)
            with self._node._lock:
                active = self._node.offboard_active
            if active:
                self._node.get_logger().info('OFFBOARD confirmed active')
                return True
            time.sleep(0.1)
        self._node.get_logger().warn(
            'OFFBOARD not confirmed — proceeding anyway')
        return False

    def _obs_and_lidar(self):
        self._spin()
        with self._node._lock:
            odom  = self._node.odom
            imu   = self._node.imu
            lidar = self._node.lidar
        lidar_raw = (np.array(lidar.ranges, dtype=np.float32)
                     if lidar else None)
        obs = build_observation(odom, imu, lidar, self.goal, self._prev_action)
        return obs, lidar_raw, odom

    def _publish_reward(self, info, done, goal_reached, collision):
        msg = Reward()
        msg.total_reward = float(sum(
            info.get(k, 0.0) for k in
            ['r_progress','r_goal','r_collision','r_prox',
             'r_alt','r_smooth','r_heading','r_time']))
        msg.goal_progress_reward = float(info.get('r_progress',  0))
        msg.goal_reached_reward  = float(info.get('r_goal',      0))
        msg.collision_penalty    = float(info.get('r_collision',  0))
        msg.proximity_penalty    = float(info.get('r_prox',       0))
        msg.altitude_penalty     = float(info.get('r_alt',        0))
        msg.time_penalty         = float(info.get('r_time',       0))
        msg.episode_done         = done
        msg.goal_reached         = goal_reached
        msg.collision_occurred   = collision
        msg.step_count           = self._step
        self._node.reward_pub.publish(msg)

    # ── Gym API ──────────────────────────────────────────────

    def reset(self, *, seed=None, options=None):
        super().reset(seed=seed)

        # ── disarm previous episode ───────────────────────────
        if self._armed:
            self._node.disarm()
            self._armed = False
            t0 = time.time()
            while time.time() - t0 < 6.0:
                self._spin(4)
                with self._node._lock:
                    if self._node.land_detected:
                        break
            time.sleep(0.5)

        if options and options.get('random_goal', False):
            rng = np.random.default_rng(seed)
            self.goal = rng.uniform(
                [2.0, -5.0, 1.5], [10.0, 5.0, 4.0]).astype(np.float32)

        self._step        = 0
        self._ep_done     = False
        self._prev_dist   = None
        self._prev_action = np.zeros(ACT_DIM, dtype=np.float32)

        self._node.get_logger().info(f'Reset — goal={self.goal}')
        self._wait_sensors(timeout=20.0)

        # ── Phase 1: warmup with POSITION heartbeat ───────────
        # PX4 needs a prior setpoint stream to accept OFFBOARD mode.
        # Position mode heartbeat + position setpoint at ground level.
        self._node.get_logger().info(
            f'Phase 1: warmup ({WARMUP_COUNT} setpoints)...')
        for _ in range(WARMUP_COUNT):
            self._node.heartbeat_position()
            self._node.send_position_setpoint(0.0, 0.0, 0.0)
            time.sleep(0.02)
            self._spin(2)

        # ── Phase 2: ARM + OFFBOARD ───────────────────────────
        self._node.arm()
        time.sleep(0.5)
        self._node.set_offboard_mode()
        self._armed = True
        self._wait_offboard(timeout=5.0)

        # ── Phase 3: takeoff to TAKEOFF_ALT (position mode) ───
        self._node.get_logger().info(
            f'Phase 3: climbing to {TAKEOFF_ALT}m...')
        t0 = time.time()
        last_log = t0
        while time.time() - t0 < TAKEOFF_TIMEOUT:
            alt = self._node.get_alt()
            if alt is not None and alt >= TAKEOFF_ALT - 0.15:
                self._node.get_logger().info(
                    f'Takeoff complete — alt={alt:.2f}m')
                break
            if alt is not None and time.time() - last_log >= 2.0:
                self._node.get_logger().info(
                    f'  climbing... {alt:.2f}m / {TAKEOFF_ALT}m')
                last_log = time.time()
            # CRITICAL: heartbeat must say position=True to match setpoint
            self._node.heartbeat_position()
            self._node.send_position_setpoint(0.0, 0.0, TAKEOFF_ALT)
            time.sleep(0.04)
            self._spin(2)

        alt = self._node.get_alt() or 0.0
        if alt < 0.3:
            self._node.get_logger().warn(
                f'Takeoff may have failed — alt={alt:.2f}m. '
                f'Check: ros2 topic echo /fmu/out/vehicle_control_mode --once')

        # ── Phase 4: stabilise hover (position mode) ──────────
        self._node.get_logger().info('Phase 4: stabilising hover...')
        for _ in range(100):   # ~4s at 25Hz
            self._node.heartbeat_position()
            self._node.send_position_setpoint(0.0, 0.0, TAKEOFF_ALT)
            time.sleep(0.04)
            self._spin(2)

        # ── Phase 5: switch to velocity mode for RL ───────────
        self._node.get_logger().info(
            f'Phase 5: handing control to RL — '
            f'alt={self._node.get_alt():.2f}m, goal={self.goal}')

        obs, _, odom = self._obs_and_lidar()
        if odom is not None:
            pos = np.array([odom.position[1], odom.position[0],
                            -odom.position[2]], dtype=np.float32)
            self._prev_dist = float(np.linalg.norm(self.goal - pos))

        return obs, {}

    def step(self, action: np.ndarray):
        assert not self._ep_done, 'Call reset() first'

        action = np.clip(action, -1.0, 1.0).astype(np.float32)

        # Scale to real velocities
        vx       = float(action[0]) * MAX_VXY
        vy       = float(action[1]) * MAX_VXY
        vz       = float(action[2]) * MAX_VZ
        yaw_rate = float(action[3]) * MAX_YAW

        # velocity mode heartbeat + setpoint
        self._node.heartbeat_velocity()
        self._node.send_velocity_setpoint(vx, vy, vz, yaw_rate)
        self._node.publish_action_debug(action)
        self._spin(4)

        obs, lidar_raw, odom = self._obs_and_lidar()

        if odom is not None:
            pos_enu = np.array([odom.position[1], odom.position[0],
                                -odom.position[2]], dtype=np.float32)
            vel_enu = np.array([odom.velocity[1], odom.velocity[0],
                                -odom.velocity[2]], dtype=np.float32)
        else:
            pos_enu = vel_enu = np.zeros(3, dtype=np.float32)

        reward, done, info = compute_reward(
            pos_enu=pos_enu, vel_enu=vel_enu, goal=self.goal,
            lidar_raw=lidar_raw, prev_dist=self._prev_dist,
            step=self._step, action=action, prev_action=self._prev_action,
        )

        self._prev_dist   = info.get('dist', self._prev_dist)
        self._prev_action = action.copy()
        self._step       += 1
        truncated         = self._step >= MAX_EP_STEPS

        self._publish_reward(info, done or truncated,
                             'goal_reached' in info,
                             'collision'    in info)

        if done or truncated:
            self._ep_done = True

        return obs, reward, done, truncated, info

    def render(self): pass

    def close(self):
        if self._armed:
            self._node.disarm()
        self._node.destroy_node()
        try:
            if rclpy.ok():
                rclpy.shutdown()
        except Exception:
            pass
