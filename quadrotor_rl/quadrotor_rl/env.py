"""
env.py  —  QuadrotorEnv  (v23 — land→disarm→teleport→takeoff reset)

Reset strategy: land → disarm → gz set_pose (while disarmed, EKF running)
               → EKF settle → four-phase takeoff.

Takeoff: Phase A  (pos ground lock, 3s)
       → Phase A2 (pos burst to 0.5m, breaks landing detector)
       → Phase B  (hybrid pos-XY + vel-Z, spiral-free climb)
       → Phase C  (pos hold 2s before RL)

Key fixes incorporated from diagnostic analysis:
  - gcs_connection_lost flag: set NAV_DLL_ACT 0
  - EKF reset storm: never kill PX4 abruptly; always land first
  - GPS drift after teleport: adaptive arm with re-teleport every 15s
  - Attitude failure: 3s attitude settle after EKF alt converges
  - OFFBOARD dropout: background heartbeat thread at 80ms
  - Battery RTL: BAT params + large capacity
"""

import math
import subprocess
import threading
import time

import numpy as np
import gymnasium as gym
from gymnasium import spaces

import rclpy
from rclpy.node import Node
from rclpy.qos import (DurabilityPolicy, HistoryPolicy,
                        QoSProfile, ReliabilityPolicy)

from px4_msgs.msg import (OffboardControlMode, TrajectorySetpoint,
                           VehicleCommand, VehicleControlMode,
                           VehicleImu, VehicleLandDetected, VehicleOdometry)
from sensor_msgs.msg import LaserScan
from quadrotor_rl_msgs.msg import Action, Reward

from quadrotor_rl.reward import RewardConfig, RewardState, compute_reward

# ── Observation / action ─────────────────────────────────────────────
LIDAR_RAYS      = 120   # downsampled from 1080 rays (every 9th) - 3 deg resolution
MAX_LIDAR_RANGE = 12.0
OBS_DIM         = 151   # 16 nav + 120 LIDAR + 15 goal/action/state
ACT_DIM         = 4
GOAL_NORM       = 6.0

# ── Action scaling ───────────────────────────────────────────────────
MAX_VXY             = 1.0
MAX_VZ              = 0.5
MAX_YAW             = 0.0
ACTION_SMOOTH_ALPHA = 0.55

# ── Episode budget ────────────────────────────────────────────────────
MIN_EP_STEPS     = 600
MAX_EP_STEPS_CAP = 600
STEPS_PER_METER  = 100

# ── Terminal bounds ───────────────────────────────────────────────────
MIN_ALT = 0.20   # reward shaping only — not crash detection
MAX_ALT = 8.0

# ── Recovery loop ─────────────────────────────────────────────────────
RECOVERY_ALT        = 4.5   # rise to this altitude during Tier 1 (above all obstacles MAX_HEIGHT=4m)
RECOVERY_TRANSIT_ALT = 4.5   # altitude for horizontal translation to origin
RECOVERY_HOLD_SEC   = 3.0   # hold at (0,0,2m) before RL resumes
RECOVERY_SETTLE_SEC = 2.5   # hold current position after timeout before rising
RECOVERY_CLEAR_DIST = 1.0   # move this far away from nearest obstacle before rising
RECOVERY_RISE_TIMEOUT = 30.0  # Tier 1 timeout: raised to 30s (climb through obstacle field)
ACTUAL_CRASH_ALT    = 0.50  # below this = actual crash detected in env
FLIP_LIMIT_DEG      = 45.0  # attitude limit for flip detection in reset

# ── Takeoff ───────────────────────────────────────────────────────────
TAKEOFF_ALT          = 2.0
TAKEOFF_TIMEOUT      = 150.0
TAKEOFF_VALID_MIN    = 1.2
TAKEOFF_HOLD_SEC     = 2.0
STABILIZE_GROUND_SEC = 3.0
LIFTOFF_TARGET       = 0.5
LIFTOFF_TIMEOUT      = 20.0
TAKEOFF_WARMUP_SEC   = 90.0
TAKEOFF_ARM_INTERVAL = 3.0
ARM_CONFIRM_POLL     = 2.0
RETELEPORT_INTERVAL  = 15.0   # re-teleport if GPS drift blocks arming

# ── Reset sequence ────────────────────────────────────────────────────
MOTORS_ZERO_SEC        = 2.0
LANDING_TIMEOUT        = 60.0
LAND_CMD_INTERVAL      = 5.0
PRE_DISARM_SETTLE      = 2.0
DISARM_CONFIRM_TIMEOUT = 10.0
POST_DISARM_SETTLE     = 1.0

# ── EKF settle after teleport ─────────────────────────────────────────
EKF_SETTLE_SEC    = 8.0    # wait for alt to converge
EKF_ATT_SETTLE    = 3.0    # extra wait for attitude after alt converges
EKF_VALID_ALT_MAX = 0.5
MAX_EKF_ATTEMPTS  = 4
EKF_INIT_TIMEOUT  = 30.0

# ── EKF horizontal stability check ────────────────────────────────────
# After teleport, GPS horizontal position drifts until EKF converges.
# We watch position[x,y] spread over a sliding window.
# Only proceed to arm when spread < H_STABLE_THRESH for H_STABLE_WINDOW s.
H_STABLE_THRESH   = 0.08   # m — max xy spread over window = "stable"
H_STABLE_WINDOW   = 10.0   # s — 4→10s: GPS must stay stable for longer before arm
H_STABLE_TIMEOUT  = 60.0   # s — give up and warn if not stable by then

# ── IMU ───────────────────────────────────────────────────────────────
IMU_DT = 0.004

# ── Heartbeat ─────────────────────────────────────────────────────────
HB_INTERVAL = 0.08

# ── Gazebo ────────────────────────────────────────────────────────────
GZ_WORLD_NAME = 'default'
GZ_DRONE_NAME = 'x500_depth_0'
_CMD_NAV_LAND = getattr(VehicleCommand, 'VEHICLE_CMD_NAV_LAND', 21)

LIDAR_TOPIC = ('/world/default/model/x500_depth_0'
               '/link/link/sensor/lidar_2d_v2/scan')

PX4_QOS = QoSProfile(
    reliability=ReliabilityPolicy.BEST_EFFORT,
    durability=DurabilityPolicy.VOLATILE,
    history=HistoryPolicy.KEEP_LAST, depth=1)


class TakeoffFailedError(RuntimeError):
    pass


# ═══════════════════════════════════════════════════════════════════════
# ROS 2 node
# ═══════════════════════════════════════════════════════════════════════

class QuadrotorRLNode(Node):
    def __init__(self):
        super().__init__('quadrotor_rl_env_node')
        self._lock = threading.Lock()
        self.odom = self.imu = self.lidar = None
        self.land_detected = self.offboard_active = self.px4_armed = False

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

        self.offboard_pub = self.create_publisher(
            OffboardControlMode, '/fmu/in/offboard_control_mode', PX4_QOS)
        self.setpoint_pub  = self.create_publisher(
            TrajectorySetpoint,  '/fmu/in/trajectory_setpoint',   PX4_QOS)
        self.cmd_pub = self.create_publisher(
            VehicleCommand, '/fmu/in/vehicle_command', PX4_QOS)
        self.action_pub = self.create_publisher(Action, '/rl/action', 10)
        # Visual odometry publisher for post-teleport EKF origin injection
        try:
            from px4_msgs.msg import VehicleOdometry as VO
            self._viso_pub = self.create_publisher(
                VO, '/fmu/in/vehicle_visual_odometry', PX4_QOS)
        except Exception:
            self._viso_pub = None
        self.reward_pub = self.create_publisher(Reward, '/rl/reward', 10)

    def _odom_cb(self, m):
        with self._lock: self.odom = m
    def _imu_cb(self, m):
        with self._lock: self.imu = m
    def _lidar_cb(self, m):
        with self._lock: self.lidar = m
    def _land_cb(self, m):
        with self._lock: self.land_detected = m.landed
    def _ctrl_cb(self, m):
        with self._lock:
            self.offboard_active = m.flag_control_offboard_enabled
            self.px4_armed       = m.flag_armed

    def _ts(self): return int(time.time() * 1e6)

    def heartbeat_position(self):
        m = OffboardControlMode(); m.timestamp = self._ts()
        m.position=True; m.velocity=m.acceleration=m.attitude=m.body_rate=False
        self.offboard_pub.publish(m)

    def heartbeat_velocity(self):
        m = OffboardControlMode(); m.timestamp = self._ts()
        m.velocity=True; m.position=m.acceleration=m.attitude=m.body_rate=False
        self.offboard_pub.publish(m)

    def heartbeat_position_velocity(self):
        """Hybrid mode: both position AND velocity enabled."""
        m = OffboardControlMode(); m.timestamp = self._ts()
        m.position=True; m.velocity=True
        m.acceleration=m.attitude=m.body_rate=False
        self.offboard_pub.publish(m)

    def send_position_setpoint(self, x, y, z, yaw=0.0):
        nan = float('nan')
        m = TrajectorySetpoint(); m.timestamp = self._ts()
        m.position=[y, x, -z]; m.velocity=[nan,nan,nan]
        m.acceleration=[nan,nan,nan]; m.yaw=yaw; m.yawspeed=nan
        self.setpoint_pub.publish(m)

    def send_velocity_setpoint(self, vx, vy, vz, yaw_rate=0.0):
        nan = float('nan')
        m = TrajectorySetpoint(); m.timestamp = self._ts()
        m.position=[nan,nan,nan]; m.velocity=[vy, vx, -vz]
        m.acceleration=[nan,nan,nan]; m.yaw=nan; m.yawspeed=yaw_rate
        self.setpoint_pub.publish(m)

    def send_zero_velocity(self):
        self.send_velocity_setpoint(0.0, 0.0, 0.0, 0.0)

    def inject_ekf_origin(self):
        """
        Inject a visual odometry message telling the EKF the drone is at
        origin (0,0,0) with zero velocity and high confidence.
        Snaps EKF horizontal position estimate to origin in 1-2s.

        Frame values confirmed from ros2 interface show px4_msgs/msg/VehicleOdometry:
          POSE_FRAME_NED     = 1  (not 2 — that is FRD)
          VELOCITY_FRAME_NED = 1  (not 2 — that is FRD)
        """
        try:
            from px4_msgs.msg import VehicleOdometry as VO
            nan = float('nan')
            m = VO()
            m.timestamp            = self._ts()
            m.timestamp_sample     = self._ts()
            m.pose_frame           = 1          # POSE_FRAME_NED = 1
            m.position             = [0.0, 0.0, 0.0]        # NED origin
            m.q                    = [1.0, 0.0, 0.0, 0.0]   # upright (w,x,y,z)
            m.velocity_frame       = 1          # VELOCITY_FRAME_NED = 1
            m.velocity             = [0.0, 0.0, 0.0]
            m.angular_velocity     = [nan, nan, nan]         # unknown
            m.position_variance    = [0.01, 0.01, 0.01]     # high confidence
            m.orientation_variance = [0.01, 0.01, 0.01]
            m.velocity_variance    = [0.01, 0.01, 0.01]
            m.reset_counter        = 0
            m.quality              = 0
            self._viso_pub.publish(m)
        except Exception:
            pass

    def send_hybrid_climb_setpoint(self, lock_x, lock_y, vz, yaw):
        """Position lock XY + velocity Z — no z-integrator wind-up."""
        nan = float('nan')
        m = TrajectorySetpoint(); m.timestamp = self._ts()
        m.position=[lock_y, lock_x, nan]
        m.velocity=[nan, nan, -vz]
        m.acceleration=[nan,nan,nan]
        m.yaw=yaw; m.yawspeed=nan
        self.setpoint_pub.publish(m)

    def _vcmd(self, cmd, p1=0.0, p2=0.0, p3=0.0, p4=float('nan'),
              p5=0.0, p6=0.0, p7=0.0):
        m = VehicleCommand(); m.timestamp = self._ts(); m.command = cmd
        m.param1=float(p1); m.param2=float(p2); m.param3=float(p3)
        m.param4=float(p4); m.param5=float(p5); m.param6=float(p6)
        m.param7=float(p7)
        m.target_system=1; m.target_component=1
        m.source_system=1; m.source_component=1; m.from_external=True
        self.cmd_pub.publish(m)

    def arm(self):
        self._vcmd(VehicleCommand.VEHICLE_CMD_COMPONENT_ARM_DISARM, p1=1.0)
    def disarm(self):
        self._vcmd(VehicleCommand.VEHICLE_CMD_COMPONENT_ARM_DISARM, p1=0.0)
    def set_offboard_mode(self):
        self._vcmd(VehicleCommand.VEHICLE_CMD_DO_SET_MODE, p1=1.0, p2=6.0)
    def land_command(self):
        self._vcmd(_CMD_NAV_LAND, p4=float('nan'))

    def get_pos_enu(self):
        with self._lock: o = self.odom
        if o is None: return None
        return np.array([o.position[1], o.position[0], -o.position[2]], np.float32)

    def get_alt(self):
        with self._lock: o = self.odom
        return float(-o.position[2]) if o is not None else None

    def get_yaw(self):
        with self._lock: o = self.odom
        if o is None: return 0.0
        q = o.q
        return math.atan2(2*(q[0]*q[3]+q[1]*q[2]), 1-2*(q[2]**2+q[3]**2))

    def get_roll_pitch(self):
        with self._lock: o = self.odom
        if o is None: return None
        q = o.q
        roll  = math.atan2(2*(q[0]*q[1]+q[2]*q[3]), 1-2*(q[1]**2+q[2]**2))
        pitch = math.asin(max(-1.0, min(1.0, 2*(q[0]*q[2]-q[3]*q[1]))))
        return roll, pitch

    def is_landed(self):
        with self._lock: return self.land_detected
    def is_offboard(self):
        with self._lock: return self.offboard_active
    def is_px4_armed(self):
        with self._lock: return self.px4_armed

    def publish_action_debug(self, action):
        m = Action(); m.use_attitude_mode = False
        m.roll_cmd=float(action[0]); m.pitch_cmd=float(action[1])
        m.thrust_cmd=float(action[2]); m.yaw_rate_cmd=float(action[3])
        self.action_pub.publish(m)

    def spin_once(self, timeout=0.02):
        rclpy.spin_once(self, timeout_sec=timeout)


# ═══════════════════════════════════════════════════════════════════════
# Observation builder
# ═══════════════════════════════════════════════════════════════════════

def build_observation(odom, imu, lidar, goal, last_action):
    # Obs layout (151D):
    # [0:3]    position ENU
    # [3:7]    quaternion
    # [7:10]   velocity ENU
    # [10:13]  angular velocity
    # [13:16]  IMU delta-velocity
    # [16:136] 120 LIDAR rays (uniform 360deg, 3deg res, downsampled from 1080)
    #          Guarantees 2+ rays on every 0.4m obstacle at 4m range.
    # [136:139] goal unit vector
    # [139]    norm distance
    # [140]    heading error
    # [141:145] last action
    # [145] spd_h  [146] spd_v  [147] alt  [148] roll  [149] pitch  [150] nearest
    obs = np.zeros(OBS_DIM, dtype=np.float32)
    nearest = MAX_LIDAR_RANGE

    if odom is not None:
        obs[0]=odom.position[1]; obs[1]=odom.position[0]; obs[2]=-odom.position[2]
        obs[3:7]=odom.q
        obs[7]=odom.velocity[1]; obs[8]=odom.velocity[0]; obs[9]=-odom.velocity[2]
        obs[10:13]=odom.angular_velocity
    if imu is not None:
        obs[13:16]=imu.delta_velocity
    if lidar is not None:
        r = np.array(lidar.ranges, dtype=np.float32)
        r = np.where(np.isfinite(r) & (r > 0.01), r, MAX_LIDAR_RANGE)
        # Uniform downsample: take every 9th ray from 1080 raw rays
        # gives true 360deg coverage at 3deg resolution.
        # Guarantees 2+ rays on every 0.4m obstacle at 4m detection range.
        # Previous code used r[:360] which was only a 120deg arc (bug fixed).
        step = max(1, len(r) // LIDAR_RAYS)
        r_down = r[::step][:LIDAR_RAYS]
        valid = r_down[r_down < MAX_LIDAR_RANGE]
        nearest = float(valid.min()) if len(valid) else MAX_LIDAR_RANGE
        obs[16:16+len(r_down)] = np.clip(r_down, 0, MAX_LIDAR_RANGE) / MAX_LIDAR_RANGE
    if odom is not None:
        pos   = np.array([odom.position[1], odom.position[0], -odom.position[2]], np.float32)
        delta = goal - pos
        dist  = float(np.linalg.norm(delta))
        obs[136:139] = delta / (dist + 1e-6)
        obs[139]     = min(dist / GOAL_NORM, 1.0)
        vel2d = np.array([odom.velocity[1], odom.velocity[0]], np.float32)
        g2d   = delta[:2]
        if np.linalg.norm(vel2d) > 0.1:
            obs[140] = math.atan2(
                vel2d[0]*g2d[1]-vel2d[1]*g2d[0],
                float(np.dot(vel2d, g2d))) / math.pi
    obs[141:145] = last_action
    if odom is not None:
        alt   = -odom.position[2]
        spd_h = math.sqrt(odom.velocity[0]**2 + odom.velocity[1]**2)
        q     = odom.q
        roll  = math.atan2(2*(q[0]*q[1]+q[2]*q[3]), 1-2*(q[1]**2+q[2]**2))
        pitch = math.asin(max(-1.0, min(1.0, 2*(q[0]*q[2]-q[3]*q[1]))))
        obs[145] = min(spd_h/5.0, 1.0)
        obs[146] = min(abs(odom.velocity[2])/3.0, 1.0)
        obs[147] = min(max(alt, 0.0)/MAX_ALT, 1.0)
        obs[148] = roll/math.pi
        obs[149] = pitch/math.pi
        obs[150] = nearest/MAX_LIDAR_RANGE
    return obs, nearest


# ═══════════════════════════════════════════════════════════════════════
# Gymnasium environment
# ═══════════════════════════════════════════════════════════════════════

class QuadrotorEnv(gym.Env):
    metadata = {'render_modes': ['human']}

    def __init__(self, goal=(5.0, 0.0, 2.0), render_mode=None,
                 random_goal=False, reward_cfg=None, has_obstacles=True):
        super().__init__()
        self.goal_default  = np.array(goal, dtype=np.float32)
        self.goal          = self.goal_default.copy()
        self.random_goal   = random_goal
        self.reward_cfg    = reward_cfg or RewardConfig()
        self.has_obstacles = has_obstacles

        self.observation_space = spaces.Box(
            low=-np.inf, high=np.inf, shape=(OBS_DIM,), dtype=np.float32)
        self.action_space = spaces.Box(
            low=-1.0, high=1.0, shape=(ACT_DIM,), dtype=np.float32)

        if not rclpy.ok():
            rclpy.init()
        self._node = QuadrotorRLNode()

        self._step          = 0
        self._max_ep_steps  = MAX_EP_STEPS_CAP
        self._ep_done       = False
        self._prev_dist     = None
        self._prev_action   = np.zeros(ACT_DIM, np.float32)
        self._smoothed_act  = np.zeros(ACT_DIM, np.float32)
        self._episode_count = 0
        self._we_armed      = False

        # Background heartbeat — keeps OFFBOARD alive during SB3 gradient updates
        self._rl_active = False
        self._hb_stop   = threading.Event()
        self._hb_thread = threading.Thread(
            target=self._hb_worker, daemon=True, name='px4_heartbeat')
        self._hb_thread.start()

        print('[QuadrotorEnv] Reset: land → disarm → teleport → EKF settle → takeoff')
        print('[QuadrotorEnv] Required PX4 params (pxh> once per sim start):')
        print('  param set NAV_DLL_ACT 0   # GCS loss → no action')
        print('  param set COM_LOW_BAT_ACT 0')
        print('  param set BAT1_CAPACITY 99000')
        print('  param set BAT_LOW_THR 0.01')
        print('  param set BAT_CRIT_THR 0.005')
        print('  param set BAT_EMERGEN_THR 0.001')
        print('  param save')

    # ── Heartbeat ──────────────────────────────────────────────────────

    def _hb_worker(self):
        """Send velocity heartbeat + zero setpoint every 80ms during RL.
        Prevents OFFBOARD dropout during SB3 gradient update pauses."""
        while not self._hb_stop.is_set():
            if self._rl_active and self._we_armed:
                try:
                    self._node.heartbeat_velocity()
                    self._node.send_zero_velocity()
                except Exception:
                    pass
            self._hb_stop.wait(HB_INTERVAL)

    # ── Helpers ────────────────────────────────────────────────────────

    def _spin(self, n=4):
        for _ in range(n): self._node.spin_once()

    def _log(self, msg):
        self._node.get_logger().info(f'[RL] {msg}')

    def _wait_sensors(self, timeout=15.0):
        t0 = last_log = time.time()
        while time.time()-t0 < timeout:
            self._spin(10)
            with self._node._lock:
                ok = self._node.odom is not None and self._node.lidar is not None
            if ok: return True
            if time.time()-last_log > 5.0:
                self._log('Waiting for sensors...'); last_log = time.time()
        self._log('ERROR: sensor wait timed out'); return False

    def _obs_and_nearest(self):
        self._spin()
        with self._node._lock:
            odom=self._node.odom; imu=self._node.imu; lidar=self._node.lidar
        obs, nearest = build_observation(odom, imu, lidar, self.goal, self._prev_action)
        return obs, nearest, odom, imu

    def _publish_reward(self, info):
        m = Reward()
        m.total_reward = float(sum(info.get(k, 0.0) for k in
            ('r_progress','r_direction','r_jerk','r_accel',
             'r_alt_hold','r_step','r_terminal')))
        m.goal_progress_reward = float(info.get('r_progress', 0.0))
        m.goal_reached_reward  = float(info.get('r_terminal', 0.0))
        m.collision_penalty    = float(info.get('r_terminal', 0.0))
        m.proximity_penalty    = float(info.get('r_alt_hold', 0.0))
        m.time_penalty         = float(info.get('r_step', 0.0))
        m.episode_done         = bool(self._ep_done)
        m.goal_reached         = 'goal_reached' in info
        m.collision_occurred   = 'collision' in info
        m.step_count           = self._step
        self._node.reward_pub.publish(m)

    # ── Reset sequence steps ────────────────────────────────────────────

    def _step_zero_motors(self):
        """Send zero velocity for MOTORS_ZERO_SEC to let drone settle."""
        self._log(f'  Step 1: zero motors ({MOTORS_ZERO_SEC:.1f}s)...')
        t0 = time.time()
        while time.time()-t0 < MOTORS_ZERO_SEC:
            self._node.heartbeat_velocity()
            self._node.send_zero_velocity()
            time.sleep(0.04); self._spin(1)

    def _step_land(self):
        """Issue LAND command and wait for landed flag."""
        self._log('  Step 2: landing...')
        self._node.land_command()
        t0 = last_cmd = time.time()
        while time.time()-t0 < LANDING_TIMEOUT:
            self._spin(2); time.sleep(0.04)
            if self._node.is_landed():
                self._log(f'  Landed ✓ ({time.time()-t0:.1f}s) — settling {PRE_DISARM_SETTLE:.1f}s...')
                t_s = time.time()
                while time.time()-t_s < PRE_DISARM_SETTLE:
                    self._spin(2); time.sleep(0.04)
                return
            if time.time()-last_cmd >= LAND_CMD_INTERVAL:
                alt = self._node.get_alt()
                self._log(f'  Still landing (alt={alt:.2f}m)...')
                self._node.land_command(); last_cmd = time.time()
        self._log('  WARNING: landing timeout — forcing disarm')

    def _step_disarm(self):
        """Disarm with retries."""
        self._log('  Step 3: disarming...')
        t0 = last_cmd = time.time()
        while time.time()-t0 < DISARM_CONFIRM_TIMEOUT:
            self._spin(4); time.sleep(0.05)
            if not self._node.is_px4_armed():
                self._we_armed = False
                self._log(f'  Disarmed ✓ ({time.time()-t0:.1f}s)')
                time.sleep(POST_DISARM_SETTLE); return
            if time.time()-last_cmd >= 2.0:
                self._node.disarm(); last_cmd = time.time()
        self._log('  WARNING: disarm timeout')
        self._we_armed = False

    def _step_teleport(self):
        """Teleport to origin while disarmed (EKF still running but grounded).
        GPS jump from a known stable grounded state is much smaller than
        from flight — drift check usually clears within 6-8s of EKF settle."""
        self._log('  Step 4: teleporting to origin...')
        req = (f'name: "{GZ_DRONE_NAME}", '
               f'position: {{x: 0.0, y: 0.0, z: 0.1}}, '
               f'orientation: {{x: 0.0, y: 0.0, z: 0.0, w: 1.0}}')
        try:
            r = subprocess.run(
                ['gz', 'service', '-s', f'/world/{GZ_WORLD_NAME}/set_pose',
                 '--reqtype', 'gz.msgs.Pose', '--reptype', 'gz.msgs.Boolean',
                 '--timeout', '2000', '--req', req],
                capture_output=True, text=True, timeout=4.0)
            ok = r.returncode == 0 and 'data: true' in r.stdout
            self._log('  Teleport OK ✓' if ok else f'  Teleport failed: {r.stdout.strip()!r}')
            if ok:
                # Inject EKF origin position for 2s immediately after teleport.
                # This snaps the EKF horizontal estimate to (0,0,0) in 1-2s
                # instead of waiting 15-20s for GPS fusion to converge naturally.
                self._log('  Injecting EKF origin position (2s burst)...')
                t_inj = time.time()
                while time.time() - t_inj < 2.0:
                    self._node.inject_ekf_origin()
                    time.sleep(0.05); self._spin(1)
            return ok
        except Exception as e:
            self._log(f'  Teleport exception: {e}'); return False

    def _step_ekf_settle(self):
        """
        Three-stage EKF settle after teleport:

        Stage 1 — Altitude convergence (EKF_SETTLE_SEC):
          Barometer settles in <1s. We wait EKF_SETTLE_SEC to be sure.
          Re-teleports if altitude hasn't converged (large GPS jump).

        Stage 2 — Attitude settle (EKF_ATT_SETTLE):
          After crash/flip, attitude EKF needs extra time to agree with
          the new upright orientation. Prevents 'Attitude failure (roll)'.

        Stage 3 — Horizontal GPS stability (H_STABLE_WINDOW, H_STABLE_THRESH):
          Root cause of episode-13 failure: GPS horizontal position was
          still drifting after a 1.8m teleport jump. The position
          controller used an unreliable EKF estimate → lateral sliding
          instead of vertical climb.
          We watch odom xy spread over a sliding window; only proceed
          when spread < H_STABLE_THRESH for H_STABLE_WINDOW seconds.
        """
        from collections import deque

        # ── Stage 1: altitude convergence ─────────────────────────────
        for attempt in range(1, MAX_EKF_ATTEMPTS+1):
            self._log(f'  Step 5a: EKF altitude settle '
                      f'{attempt}/{MAX_EKF_ATTEMPTS} ({EKF_SETTLE_SEC:.0f}s)...')
            t0 = last_log = time.time()
            while time.time()-t0 < EKF_SETTLE_SEC:
                self._spin(4); time.sleep(0.05)
                if time.time()-last_log > 3.0:
                    alt = self._node.get_alt()
                    if alt is not None: self._log(f'  EKF alt={alt:.3f}m')
                    last_log = time.time()
            alt = self._node.get_alt()
            if alt is not None and alt <= EKF_VALID_ALT_MAX:
                self._log(f'  EKF alt={alt:.3f}m ✓')
                break
            self._log(f'  EKF not settled (alt={alt}) — re-teleporting...')
            self._step_teleport()
            time.sleep(1.0); self._spin(10)
        else:
            self._log('  WARNING: altitude settle failed — proceeding')

        # ── Stage 2: attitude settle ───────────────────────────────────
        self._log(f'  Step 5b: attitude settle ({EKF_ATT_SETTLE:.0f}s)...')
        t_att = time.time()
        while time.time()-t_att < EKF_ATT_SETTLE:
            self._spin(4); time.sleep(0.05)
        self._log('  Attitude settled ✓')

        # ── Stage 3: horizontal GPS stability ─────────────────────────
        self._log(f'  Step 5c: waiting for GPS horizontal stability '
                  f'(spread<{H_STABLE_THRESH}m over {H_STABLE_WINDOW:.0f}s, '
                  f'timeout={H_STABLE_TIMEOUT:.0f}s)...')
        history = deque()   # (timestamp, x, y)
        t0 = last_log = time.time()
        stable_since = None

        while time.time()-t0 < H_STABLE_TIMEOUT:
            self._spin(4); time.sleep(0.1)
            pos = self._node.get_pos_enu()
            if pos is None: continue

            now = time.time()
            history.append((now, float(pos[0]), float(pos[1])))

            # Drop samples older than the window
            while history and now - history[0][0] > H_STABLE_WINDOW:
                history.popleft()

            if len(history) < 10:
                continue   # not enough samples yet

            xs = [p[1] for p in history]
            ys = [p[2] for p in history]
            x_spread = max(xs) - min(xs)
            y_spread = max(ys) - min(ys)
            spread   = math.sqrt(x_spread**2 + y_spread**2)

            if now - last_log >= 5.0:
                self._log(f'  GPS H-spread={spread:.4f}m '
                          f'(x±{x_spread/2:.4f}, y±{y_spread/2:.4f})m '
                          f'[need <{H_STABLE_THRESH}m]')
                last_log = now

            if spread < H_STABLE_THRESH:
                if stable_since is None:
                    stable_since = now
                    self._log(f'  GPS spread={spread:.4f}m < {H_STABLE_THRESH}m — '
                              f'holding for {H_STABLE_WINDOW:.0f}s...')
                elif now - stable_since >= H_STABLE_WINDOW:
                    self._log(f'  GPS horizontal stable ✓ '
                              f'(spread={spread:.4f}m, '
                              f'took {now-t0:.1f}s)')
                    return True
            else:
                if stable_since is not None:
                    self._log(f'  GPS spread spiked to {spread:.4f}m — resetting window')
                stable_since = None

        self._log(f'  WARNING: GPS horizontal did not fully stabilise in '
                  f'{H_STABLE_TIMEOUT:.0f}s — proceeding anyway '
                  f'(arm may be retried if GPS drift flag fires)')
        return False

    # ── First-episode EKF init ─────────────────────────────────────────

    def _wait_ekf_init(self):
        """Poll until EKF altitude is sane (first episode only)."""
        self._log(f'  EKF init wait (max {EKF_INIT_TIMEOUT:.0f}s)...')
        t0 = last_log = time.time()
        while time.time()-t0 < EKF_INIT_TIMEOUT:
            self._spin(4); time.sleep(0.1)
            alt = self._node.get_alt()
            if alt is not None and alt >= -0.20:
                self._log(f'  EKF init OK — alt={alt:.3f}m ✓'); return
            if time.time()-last_log > 3.0:
                self._log(f'  EKF init... alt={alt}'); last_log = time.time()
        self._log('  WARNING: EKF init timed out — proceeding')

    # ── Four-phase takeoff ─────────────────────────────────────────────

    def _vertical_takeoff(self):
        """
        OFFBOARD-first takeoff sequence (confirmed working for this PX4 setup):
          stream setpoints → arm → OFFBOARD → Phase A → A2 → Phase B → Phase C

        Phase A  — Position (0,0,0.2): 3s ground lock, XY integrator zeroes.
        Phase A2 — Position (lock_x,lock_y,0.5): liftoff burst.
                   Position error overrides MPC thrust clamp → lifts in <3s.
        Phase B  — Hybrid (pos XY + vel Z): spiral-free climb to TAKEOFF_ALT.
                   XY held by PID; Z velocity-controlled (no integrator wind-up).
        Phase C  — Position hold 2s before RL begins.
        """
        self._log('  Four-phase OFFBOARD takeoff...')

        # ── Arm: stream setpoints first, then arm ──────────────────────
        # OFFBOARD requires setpoints streaming before arm is accepted.
        self._log(f'  Adaptive arm (max {TAKEOFF_WARMUP_SEC:.0f}s, '
                  f're-teleport/{RETELEPORT_INTERVAL:.0f}s)...')
        t0 = time.time()
        last_arm_t    = t0 - TAKEOFF_ARM_INTERVAL
        last_retele_t = t0
        arm_confirmed = False

        while time.time()-t0 < TAKEOFF_WARMUP_SEC:
            self._node.heartbeat_position()
            self._node.send_position_setpoint(0.0, 0.0, TAKEOFF_ALT)
            time.sleep(0.04); self._spin(1)
            now = time.time()

            if now - last_arm_t >= TAKEOFF_ARM_INTERVAL:
                self._log(f'  Attempting arm at {now-t0:.1f}s...')
                self._node.arm(); last_arm_t = now
                t_poll = time.time()
                while time.time()-t_poll < ARM_CONFIRM_POLL:
                    self._node.heartbeat_position()
                    self._node.send_position_setpoint(0.0, 0.0, TAKEOFF_ALT)
                    time.sleep(0.05); self._spin(1)
                    if self._node.is_px4_armed():
                        self._we_armed = True
                        self._log(f'  Arm accepted at {time.time()-t0:.1f}s ✓')
                        arm_confirmed = True; break
                if arm_confirmed: break

            if not arm_confirmed and now - last_retele_t >= RETELEPORT_INTERVAL:
                self._log(f'  Arm denied at {now-t0:.1f}s — re-teleporting...')
                self._step_teleport()
                time.sleep(2.0); self._spin(20)
                last_retele_t = now

        if not arm_confirmed:
            raise TakeoffFailedError(
                f'PX4 refused arm after {TAKEOFF_WARMUP_SEC:.0f}s')

        # ── OFFBOARD mode ──────────────────────────────────────────────
        self._node.set_offboard_mode()
        t_ob = time.time()
        while time.time()-t_ob < 6.0:
            self._node.heartbeat_position()
            self._node.send_position_setpoint(0.0, 0.0, TAKEOFF_ALT)
            time.sleep(0.05); self._spin(2)
            if self._node.is_offboard():
                self._log(f'  OFFBOARD ✓ ({time.time()-t_ob:.1f}s)'); break
        else:
            self._log('  WARNING: OFFBOARD not confirmed — proceeding')

        # ── Phase A: ground lock ───────────────────────────────────────
        self._log(f'  Phase A: ground lock ({STABILIZE_GROUND_SEC:.1f}s)...')
        t_a = time.time()
        while time.time()-t_a < STABILIZE_GROUND_SEC:
            self._node.heartbeat_position()
            self._node.send_position_setpoint(0.0, 0.0, 0.2)
            time.sleep(0.04); self._spin(1)

        pos_a = self._node.get_pos_enu()
        lock_x = float(pos_a[0]) if pos_a is not None else 0.0
        lock_y = float(pos_a[1]) if pos_a is not None else 0.0
        locked_yaw = self._node.get_yaw()
        self._log(f'  Phase A done — lock=({lock_x:+.3f},{lock_y:+.3f})m '
                  f'yaw={math.degrees(locked_yaw):.1f}° ✓')

        # ── Phase A2: liftoff burst ────────────────────────────────────
        self._log(f'  Phase A2: liftoff burst to {LIFTOFF_TARGET}m...')
        t_lift = time.time()
        while time.time()-t_lift < LIFTOFF_TIMEOUT:
            self._node.heartbeat_position()
            self._node.send_position_setpoint(lock_x, lock_y, LIFTOFF_TARGET,
                                               yaw=locked_yaw)
            time.sleep(0.04); self._spin(1)
            alt = self._node.get_alt()
            if alt is not None and alt > 0.25:
                self._log(f'  Phase A2 done — alt={alt:.2f}m '
                          f'({time.time()-t_lift:.1f}s) ✓'); break
        else:
            self._log('  Phase A2 WARNING: timed out — proceeding to Phase B')

        # ── Phase B: hybrid climb ──────────────────────────────────────
        CLIMB_RATE = 0.6
        self._log(f'  Phase B: hybrid climb to {TAKEOFF_ALT}m '
                  f'at {CLIMB_RATE}m/s...')
        t_climb = last_log = time.time()
        while time.time()-t_climb < TAKEOFF_TIMEOUT:
            alt = self._node.get_alt()
            if alt is not None and alt >= TAKEOFF_ALT - 0.15:
                self._log(f'  Phase B done — alt={alt:.2f}m ✓'); break
            if alt is not None and time.time()-last_log >= 8.0:
                pos_now = self._node.get_pos_enu()
                xy = (f'({pos_now[0]:+.2f},{pos_now[1]:+.2f})'
                      if pos_now is not None else '?')
                self._log(f'    climbing... alt={alt:.2f}m xy={xy}m')
                last_log = time.time()
            self._node.heartbeat_position_velocity()
            self._node.send_hybrid_climb_setpoint(
                lock_x, lock_y, CLIMB_RATE, locked_yaw)
            time.sleep(0.04); self._spin(1)
        else:
            self._log(
                f'  Phase B WARNING: timed out at alt={self._node.get_alt():.2f}m')

        # ── Phase C: hold before RL ────────────────────────────────────
        pos_c  = self._node.get_pos_enu()
        hold_x = float(pos_c[0]) if pos_c is not None else lock_x
        hold_y = float(pos_c[1]) if pos_c is not None else lock_y
        self._log(f'  Phase C: hold ({hold_x:+.2f},{hold_y:+.2f},'
                  f'{TAKEOFF_ALT}m) for {TAKEOFF_HOLD_SEC}s...')
        t_hold = time.time()
        while time.time()-t_hold < TAKEOFF_HOLD_SEC:
            self._node.heartbeat_position()
            self._node.send_position_setpoint(
                hold_x, hold_y, TAKEOFF_ALT, yaw=locked_yaw)
            time.sleep(0.04); self._spin(1)

        return self._node.get_alt() or 0.0

    # ── Full episode reset ─────────────────────────────────────────────

    def _tier1_reset(self, timed_out=False):
        """
        Fast airborne reset. PX4 stays armed throughout.

        Empty world (has_obstacles=False):
          Fly directly to (0,0,2m) and hold. ~10s total.

        Obstacle world (has_obstacles=True):
          1. [timeout only] Settle + nudge away from nearest obstacle
          2. Check OFFBOARD active — re-engage if needed
          3. Rise to RECOVERY_ALT (4.5m) at current X,Y
          4. Translate horizontally to (0,0,4.5m)
          5. Descend to 2m, hold RECOVERY_HOLD_SEC
        """
        self._rl_active = False
        self._log("╔══ TIER 1 RESET ══╗")

        pos_now = self._node.get_pos_enu()
        cur_x = float(pos_now[0]) if pos_now is not None else 0.0
        cur_y = float(pos_now[1]) if pos_now is not None else 0.0

        # ── OFFBOARD check ─────────────────────────────────────────────
        if not self._node.is_offboard():
            self._log("  OFFBOARD lost — re-engaging...")
            self._node.set_offboard_mode()
            t_ob = time.time()
            while time.time() - t_ob < 5.0:
                self._node.heartbeat_position()
                self._node.send_position_setpoint(cur_x, cur_y,
                                                   self._node.get_alt() or TAKEOFF_ALT)
                time.sleep(0.05); self._spin(2)
                if self._node.is_offboard():
                    self._log("  OFFBOARD re-engaged ✓"); break
            else:
                self._log("  OFFBOARD re-engage failed — escalating to Tier 2")
                return False

        # ── EMPTY WORLD: fly directly to origin at 2m ─────────────────
        if not self.has_obstacles:
            self._log("  Empty world — flying direct to (0,0,2m)...")
            t_direct = time.time()
            while time.time() - t_direct < 20.0:
                self._node.heartbeat_position()
                self._node.send_position_setpoint(0.0, 0.0, TAKEOFF_ALT)
                time.sleep(0.04); self._spin(1)
                pos = self._node.get_pos_enu()
                if pos is not None:
                    err = math.sqrt(pos[0]**2 + pos[1]**2
                                    + (pos[2]-TAKEOFF_ALT)**2)
                    if err < 0.25:
                        break
            t_hold = time.time()
            while time.time() - t_hold < RECOVERY_HOLD_SEC:
                self._node.heartbeat_position()
                self._node.send_position_setpoint(0.0, 0.0, TAKEOFF_ALT)
                time.sleep(0.04); self._spin(1)
            self._log("╚══ TIER 1 RESET COMPLETE ══╝")
            return True

        # ── OBSTACLE WORLD ─────────────────────────────────────────────

        # Step 0: settle + nudge (timeout case only)
        if timed_out:
            t_settle = time.time()
            while time.time() - t_settle < RECOVERY_SETTLE_SEC:
                self._node.heartbeat_position()
                self._node.send_position_setpoint(cur_x, cur_y,
                                                   self._node.get_alt() or TAKEOFF_ALT)
                time.sleep(0.04); self._spin(1)

            with self._node._lock:
                lidar = self._node.lidar
            if lidar is not None:
                ranges = np.array(lidar.ranges, dtype=np.float32)
                ranges = np.where(np.isfinite(ranges) & (ranges > 0.01),
                                  ranges, MAX_LIDAR_RANGE)
                nearest_idx  = int(np.argmin(ranges))
                nearest_dist = float(ranges[nearest_idx])
                if nearest_dist < 1.5:
                    sensor_angle = (lidar.angle_min
                                    + nearest_idx * lidar.angle_increment)
                    world_angle  = sensor_angle + self._node.get_yaw()
                    nudge_x = cur_x - RECOVERY_CLEAR_DIST * math.cos(world_angle)
                    nudge_y = cur_y - RECOVERY_CLEAR_DIST * math.sin(world_angle)
                    self._log(f"  Nudging away from obstacle at {nearest_dist:.2f}m "
                              f"(world {math.degrees(world_angle):.0f}°)...")
                    t_nudge = time.time()
                    while time.time() - t_nudge < 5.0:
                        self._node.heartbeat_position()
                        self._node.send_position_setpoint(
                            nudge_x, nudge_y,
                            self._node.get_alt() or TAKEOFF_ALT)
                        time.sleep(0.04); self._spin(1)
                        pos_n = self._node.get_pos_enu()
                        if pos_n is not None:
                            if math.sqrt((pos_n[0]-nudge_x)**2 +
                                         (pos_n[1]-nudge_y)**2) < 0.3:
                                break
                    pos_now = self._node.get_pos_enu()
                    cur_x = float(pos_now[0]) if pos_now is not None else nudge_x
                    cur_y = float(pos_now[1]) if pos_now is not None else nudge_y

        # Step 1: rise to 4.5m at current X,Y (clears all obstacles)
        self._log(f"  Rising to {RECOVERY_ALT}m...")
        t0 = time.time()
        while time.time() - t0 < RECOVERY_RISE_TIMEOUT:
            self._node.heartbeat_position()
            self._node.send_position_setpoint(cur_x, cur_y, RECOVERY_ALT)
            time.sleep(0.04); self._spin(1)
            alt = self._node.get_alt()
            if alt is not None and alt >= RECOVERY_ALT - 0.3:
                break
        else:
            alt = self._node.get_alt() or 0.0
            rp  = self._node.get_roll_pitch()
            flipped = (rp is not None and
                       (abs(rp[0]) > math.radians(FLIP_LIMIT_DEG) or
                        abs(rp[1]) > math.radians(FLIP_LIMIT_DEG)))
            grounded = alt < ACTUAL_CRASH_ALT
            if flipped or grounded:
                self._log("  Stuck/flipped — attempting flip recovery...")
                recovered = self._flip_recovery()
                return recovered  # False → Tier 2

        # Step 2: translate to (0,0,4.5m) above all obstacles
        t1 = time.time()
        while time.time() - t1 < 20.0:
            self._node.heartbeat_position()
            self._node.send_position_setpoint(0.0, 0.0, RECOVERY_ALT)
            time.sleep(0.04); self._spin(1)
            pos = self._node.get_pos_enu()
            if pos is not None:
                if math.sqrt(pos[0]**2 + pos[1]**2) < 0.3:
                    break

        # Step 3: descend to 2m
        t2 = time.time()
        while time.time() - t2 < 20.0:
            self._node.heartbeat_position()
            self._node.send_position_setpoint(0.0, 0.0, TAKEOFF_ALT)
            time.sleep(0.04); self._spin(1)
            alt = self._node.get_alt()
            if alt is not None and abs(alt - TAKEOFF_ALT) < 0.2:
                break

        # Step 4: hold before RL
        t3 = time.time()
        while time.time() - t3 < RECOVERY_HOLD_SEC:
            self._node.heartbeat_position()
            self._node.send_position_setpoint(0.0, 0.0, TAKEOFF_ALT)
            time.sleep(0.04); self._spin(1)

        self._log("╚══ TIER 1 RESET COMPLETE ══╝")
        return True

    def _flip_recovery(self):
        """
        Recovery for flipped/grounded drone when Tier 1 rise fails.

        Strategy (up to 3 attempts):
          1. Teleport to origin upright (identity quaternion)
          2. Immediately send strong upward position setpoint
          3. Wait up to 10s for alt > 1.0m (airborne confirmation)
          4. If airborne → proceed with normal Tier 1 climb sequence

        Bypasses disarm/land entirely — teleport resets pose,
        immediate position command gets drone airborne before
        physics can cause another flip.
        Falls through to _full_reset() only if all 3 attempts fail.
        """
        MAX_FLIP_ATTEMPTS = 3
        self._log("  ╔══ FLIP RECOVERY (teleport+takeoff loop) ══╗")

        for attempt in range(1, MAX_FLIP_ATTEMPTS + 1):
            self._log(f"  Attempt {attempt}/{MAX_FLIP_ATTEMPTS}: teleporting upright...")

            # Step 1: teleport to origin, upright orientation
            req = (f'name: "{GZ_DRONE_NAME}", '
                   f'position: {{x: 0.0, y: 0.0, z: 0.1}}, '
                   f'orientation: {{x: 0.0, y: 0.0, z: 0.0, w: 1.0}}')
            try:
                r = subprocess.run(
                    ['gz', 'service', '-s', f'/world/{GZ_WORLD_NAME}/set_pose',
                     '--reqtype', 'gz.msgs.Pose', '--reptype', 'gz.msgs.Boolean',
                     '--timeout', '2000', '--req', req],
                    capture_output=True, text=True, timeout=4.0)
                ok = r.returncode == 0 and 'data: true' in r.stdout
                self._log(f"  Teleport {'OK ✓' if ok else 'FAILED'}")
            except Exception as e:
                self._log(f"  Teleport exception: {e}")

            time.sleep(0.3); self._spin(10)

            # Step 2: immediately send strong upward position setpoint
            # Keep OFFBOARD heartbeat going — do not try to disarm
            self._log("  Sending upward position command (0,0,2m)...")
            t_up = time.time()
            airborne = False
            while time.time() - t_up < 10.0:
                self._node.heartbeat_position()
                self._node.send_position_setpoint(0.0, 0.0, TAKEOFF_ALT)
                time.sleep(0.04); self._spin(1)
                alt = self._node.get_alt()
                if alt is not None and alt > 1.0:
                    self._log(f"  Airborne at {alt:.2f}m ✓")
                    airborne = True
                    break

            if airborne:
                # Step 3: hold at 2m then resume normal Tier 1 flow
                self._log(f"  Holding {RECOVERY_HOLD_SEC}s before RL...")
                t_hold = time.time()
                while time.time() - t_hold < RECOVERY_HOLD_SEC:
                    self._node.heartbeat_position()
                    self._node.send_position_setpoint(0.0, 0.0, TAKEOFF_ALT)
                    time.sleep(0.04); self._spin(1)
                self._log("  ╚══ FLIP RECOVERY COMPLETE ══╝")
                return True

            self._log(f"  Attempt {attempt} failed — drone still grounded")
            time.sleep(2.0); self._spin(20)

        self._log("  ╚══ FLIP RECOVERY FAILED — escalating to full reset ══╝")
        return False

    def _full_reset(self):
        """
        land → disarm → teleport → EKF settle → takeoff.

        PX4 is never killed. The preflight state machine is never corrupted
        by an abrupt EKF reset storm. GPS drift after teleport is handled by:
          1. Teleporting from a stable grounded/disarmed state (small jump)
          2. EKF settle wait with re-teleport if needed
          3. Adaptive arm with re-teleport every 15s if GPS still blocking
        """
        self._rl_active = False
        self._log('╔══════════ EPISODE RESET ══════════╗')

        self._step_zero_motors()
        self._step_land()
        self._step_disarm()
        self._step_teleport()
        self._step_ekf_settle()

        # Retry takeoff up to 3 times before giving up.
        # Phase A2 occasionally times out when the landing detector is slow
        # to release — a second attempt almost always succeeds.
        MAX_TAKEOFF_ATTEMPTS = 3
        alt = 0.0
        for t_attempt in range(1, MAX_TAKEOFF_ATTEMPTS + 1):
            if t_attempt > 1:
                self._log(f'  Takeoff attempt {t_attempt}/{MAX_TAKEOFF_ATTEMPTS}...')
            alt = self._vertical_takeoff()
            if alt >= TAKEOFF_VALID_MIN:
                break
            self._log(f'  Takeoff attempt {t_attempt} insufficient '
                      f'(alt={alt:.2f}m) — retrying...')
            # Brief settle before retry
            time.sleep(3.0); self._spin(20)
        else:
            raise TakeoffFailedError(
                f'Takeoff failed after {MAX_TAKEOFF_ATTEMPTS} attempts: '
                f'alt={alt:.2f}m < {TAKEOFF_VALID_MIN}m')

        self._log(f'╚══════════ RESET COMPLETE (alt={alt:.2f}m) ══════════╝')

    # ── Gym API ────────────────────────────────────────────────────────

    def reset(self, *, seed=None, options=None):
        self._rl_active = False
        super().reset(seed=seed)
        self._episode_count += 1

        if self.random_goal or (options and options.get('random_goal')):
            rng = np.random.default_rng(seed)
            self.goal = rng.uniform(
                [3.0,-3.0,1.5], [7.0,3.0,3.0]).astype(np.float32)
        else:
            self.goal = self.goal_default.copy()

        self._step         = 0
        self._ep_done      = False
        self._ep_timed_out = False
        self._prev_dist    = None
        self._prev_action  = np.zeros(ACT_DIM, np.float32)
        self._smoothed_act = np.zeros(ACT_DIM, np.float32)

        print()
        self._log(f'═══ Episode {self._episode_count} ═══')
        self._log(f'Goal ENU: ({self.goal[0]:+.2f}, {self.goal[1]:+.2f}, '
                  f'{self.goal[2]:.2f})m')

        self._wait_sensors(timeout=15.0)

        if not self._we_armed:
            # First episode: PX4 already running, just take off
            self._log('First episode: EKF init + takeoff')
            self._wait_ekf_init()
            alt = self._vertical_takeoff()
            if alt < TAKEOFF_VALID_MIN:
                self._log(f'  Initial takeoff only {alt:.2f}m — full reset')
                self._full_reset()
        elif self._we_armed:
            # Try Tier 1 fast recovery first (drone stays armed)
            # Pass timed_out=True so the recovery loop knows to
            # settle and nudge before rising (drone is airborne at episode end)
            tier1_ok = self._tier1_reset(timed_out=self._ep_timed_out)
            if not tier1_ok:
                # Tier 1 failed (flip or stuck) — fall back to Tier 2 full reset
                self._log('Tier 1 failed — escalating to Tier 2 (full reset)')
                self._full_reset()

        obs, _, odom, _ = self._obs_and_nearest()
        if odom is not None:
            pos = np.array([odom.position[1], odom.position[0],
                            -odom.position[2]], np.float32)
            self._prev_dist = float(np.linalg.norm(self.goal - pos))

        self._max_ep_steps = max(
            MIN_EP_STEPS,
            min(MAX_EP_STEPS_CAP,
                int(STEPS_PER_METER * self._prev_dist)
                if self._prev_dist else MAX_EP_STEPS_CAP))

        alt_now  = self._node.get_alt() or 0.0
        dist_str = f'{self._prev_dist:.2f}m' if self._prev_dist else 'N/A'
        self._log(f'RL begins — alt={alt_now:.2f}m  dist={dist_str}  '
                  f'steps={self._max_ep_steps}')

        self._rl_active = True
        return obs, {}

    def step(self, action: np.ndarray):
        if self._ep_done:
            raise RuntimeError('step() on finished episode — call reset()')

        action = np.clip(action, -1.0, 1.0).astype(np.float32)
        self._smoothed_act = (ACTION_SMOOTH_ALPHA * self._smoothed_act
                              + (1.0 - ACTION_SMOOTH_ALPHA) * action)
        sent = self._smoothed_act

        self._node.heartbeat_velocity()
        self._node.send_velocity_setpoint(
            float(sent[0])*MAX_VXY,
            float(sent[1])*MAX_VXY,
            float(sent[2])*MAX_VZ,
            float(sent[3])*MAX_YAW)
        self._node.publish_action_debug(action)
        self._spin(4)

        obs, nearest, odom, imu = self._obs_and_nearest()

        if odom is not None:
            pos_enu = np.array([odom.position[1], odom.position[0],
                                -odom.position[2]], np.float32)
            vel_enu = np.array([odom.velocity[1], odom.velocity[0],
                                -odom.velocity[2]], np.float32)
            ang_vel = np.array(odom.angular_velocity, np.float32)
        else:
            pos_enu = vel_enu = ang_vel = np.zeros(3, np.float32)

        lin_acc = (np.array(imu.delta_velocity, np.float32) / IMU_DT
                   if imu is not None else np.zeros(3, np.float32))

        rp = self._node.get_roll_pitch()
        roll, pitch = rp if rp is not None else (0.0, 0.0)

        rs = RewardState(
            position=pos_enu, velocity=vel_enu, goal=self.goal,
            nearest_obstacle=nearest, action=action,
            prev_action=self._prev_action, prev_dist=self._prev_dist,
            step=self._step, roll=roll, pitch=pitch,
            takeoff_alt=TAKEOFF_ALT, angular_velocity=ang_vel,
            lin_acceleration=lin_acc,
        )
        reward, done, info = compute_reward(rs, self.reward_cfg)

        self._prev_dist   = info.get('dist', self._prev_dist)
        self._prev_action = action.copy()
        self._step       += 1

        truncated = self._step >= self._max_ep_steps

        if done or truncated:
            self._ep_done    = True
            self._rl_active  = False
            self._ep_timed_out = truncated and not done  # True = timeout, False = crash

        self._publish_reward(info)
        return obs, reward, done, truncated, info

    def render(self): pass

    def close(self):
        self._hb_stop.set()
        self._rl_active = False
        for fn in [
            lambda: self._we_armed and self._node.disarm(),
            lambda: self._node.destroy_node(),
            lambda: rclpy.ok() and rclpy.shutdown(),
        ]:
            try: fn()
            except Exception: pass
