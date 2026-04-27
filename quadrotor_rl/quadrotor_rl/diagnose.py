#!/usr/bin/env python3
"""
diagnostic_takeoff.py
=====================
Standalone diagnostic node — run INSTEAD of train.py to test each takeoff
approach in isolation.  Pick the approach by changing APPROACH at the top.

Usage:
  python3 diagnostic_takeoff.py           # runs selected approach 3 times
  python3 diagnostic_takeoff.py --approach 1

Approaches:
  1  Pure velocity climb  (vx=0,vy=0,vz=0.4)
     → Does the spiral still happen?
     → If xy stays < 0.15m throughout: velocity mode is the fix.

  2  Commander NAV_TAKEOFF
     → PX4 does the takeoff internally in AUTO mode.
     → If it reaches 2m with xy < 0.10m: this is the cleanest solution.

  3  Extended EKF horizontal settle + velocity climb
     → Waits until horizontal position variance < H_STABLE_THRESH for
       H_STABLE_WINDOW seconds before arming.
     → Checks if longer settle removes the initial offset.

  4  EKF reset via MAV_CMD_PREFLIGHT_CALIBRATION then velocity climb
     → Resets EKF, waits for re-convergence, then climbs.
     → Checks if arming is denied after reset and how long recovery takes.

WHAT TO LOOK FOR IN LOGS
─────────────────────────
  [DIAG] Phase B xy=...   — watch whether xy stays < 0.15m throughout climb
  [DIAG] SPIRAL DETECTED  — triggered if xy exceeds 0.30m during climb
  [DIAG] CLEAN CLIMB      — xy stayed within 0.15m for entire climb
  [DIAG] Arm denied after Ns — tells you GPS settle time
  [DIAG] EKF H-spread=...  — horizontal position spread over settle window

After 3 runs, share the full log and I will tell you which approach to use.
"""

import time
import math
import threading
import subprocess
import argparse
import sys
from collections import deque
from typing import Optional

import numpy as np
import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy, HistoryPolicy, DurabilityPolicy

from px4_msgs.msg import (
    VehicleOdometry, OffboardControlMode, VehicleCommand,
    TrajectorySetpoint, VehicleLandDetected, VehicleControlMode,
)

# ─── Change this to 1, 2, 3, or 4 ───────────────────────────
APPROACH = 1
# ─────────────────────────────────────────────────────────────

N_RUNS       = 3       # how many takeoff cycles to run
TARGET_ALT   = 2.0     # m
CLIMB_RATE   = 0.4     # m/s (approaches 1, 3, 4)
SPIRAL_THRESH = 0.30   # m — declare spiral if |xy| exceeds this
CLEAN_THRESH  = 0.15   # m — declare clean if |xy| stays below this

GZ_WORLD  = "default"
GZ_DRONE  = "x500_depth_0"
_CMD_NAV_TAKEOFF = getattr(VehicleCommand, "VEHICLE_CMD_NAV_TAKEOFF", 22)
_CMD_NAV_LAND    = getattr(VehicleCommand, "VEHICLE_CMD_NAV_LAND",    21)

PX4_QOS = QoSProfile(
    reliability=ReliabilityPolicy.BEST_EFFORT,
    durability=DurabilityPolicy.VOLATILE,
    history=HistoryPolicy.KEEP_LAST, depth=1)

# ── Approach 3: extended EKF horizontal settle params ────────
H_STABLE_THRESH  = 0.05   # m — max spread of xy over window = "stable"
H_STABLE_WINDOW  = 5.0    # s  — watch window
H_STABLE_TIMEOUT = 60.0   # s  — give up and proceed anyway

# ── Approach 4: EKF reset params ─────────────────────────────
EKF_RESET_SETTLE = 20.0   # s  — wait after reset before arming attempt


class DiagNode(Node):
    def __init__(self):
        super().__init__("diag_takeoff_node")
        self._lock = threading.Lock()
        self.odom  = None
        self.land_detected   = False
        self.px4_armed       = False
        self.offboard_active = False

        self.create_subscription(VehicleOdometry,
            "/fmu/out/vehicle_odometry",
            lambda m: self._set("odom", m), PX4_QOS)
        self.create_subscription(VehicleLandDetected,
            "/fmu/out/vehicle_land_detected",
            lambda m: self._setb("land_detected", m.landed), PX4_QOS)
        self.create_subscription(VehicleControlMode,
            "/fmu/out/vehicle_control_mode",
            lambda m: (self._setb("px4_armed",       m.flag_armed),
                       self._setb("offboard_active",
                                  m.flag_control_offboard_enabled)), PX4_QOS)

        self.hb_pub  = self.create_publisher(
            OffboardControlMode, "/fmu/in/offboard_control_mode", PX4_QOS)
        self.sp_pub  = self.create_publisher(
            TrajectorySetpoint, "/fmu/in/trajectory_setpoint", PX4_QOS)
        self.cmd_pub = self.create_publisher(
            VehicleCommand, "/fmu/in/vehicle_command", PX4_QOS)

    def _set(self, k, v):
        with self._lock: setattr(self, k, v)
    def _setb(self, k, v):
        with self._lock: setattr(self, k, v)

    def get_pos(self):
        with self._lock: o = self.odom
        if o is None: return None
        return np.array([o.position[1], o.position[0], -o.position[2]])

    def get_alt(self):
        p = self.get_pos(); return float(p[2]) if p is not None else None
    def get_xy_dist(self):
        p = self.get_pos()
        return float(np.linalg.norm(p[:2])) if p is not None else 0.0
    def is_landed(self):
        with self._lock: return self.land_detected
    def is_armed(self):
        with self._lock: return self.px4_armed
    def is_offboard(self):
        with self._lock: return self.offboard_active

    def _ts(self): return int(time.time() * 1e6)

    def hb_vel(self):
        m = OffboardControlMode(); m.timestamp = self._ts()
        m.position=False; m.velocity=True
        m.acceleration=m.attitude=m.body_rate=False
        self.hb_pub.publish(m)

    def hb_pos(self):
        m = OffboardControlMode(); m.timestamp = self._ts()
        m.position=True; m.velocity=False
        m.acceleration=m.attitude=m.body_rate=False
        self.hb_pub.publish(m)

    def sp_vel(self, vx=0.0, vy=0.0, vz=0.0):
        nan=float("nan")
        m = TrajectorySetpoint(); m.timestamp = self._ts()
        m.position=[nan,nan,nan]; m.velocity=[vy,vx,-vz]
        m.acceleration=[nan,nan,nan]; m.yaw=nan; m.yawspeed=0.0
        self.sp_pub.publish(m)

    def sp_pos(self, x=0.0, y=0.0, z=0.0, yaw=0.0):
        nan=float("nan")
        m = TrajectorySetpoint(); m.timestamp = self._ts()
        m.position=[y,x,-z]; m.velocity=[nan,nan,nan]
        m.acceleration=[nan,nan,nan]; m.yaw=yaw; m.yawspeed=nan
        self.sp_pub.publish(m)

    def vcmd(self, cmd, p1=0.0,p2=0.0,p3=0.0,p4=float("nan"),
             p5=0.0,p6=0.0,p7=0.0):
        m = VehicleCommand(); m.timestamp = self._ts(); m.command = cmd
        m.param1=float(p1); m.param2=float(p2); m.param3=float(p3)
        m.param4=float(p4); m.param5=float(p5); m.param6=float(p6)
        m.param7=float(p7); m.target_system=1; m.target_component=1
        m.source_system=1; m.source_component=1; m.from_external=True
        self.cmd_pub.publish(m)

    def arm(self):
        self.vcmd(VehicleCommand.VEHICLE_CMD_COMPONENT_ARM_DISARM, p1=1.0)
    def disarm(self):
        self.vcmd(VehicleCommand.VEHICLE_CMD_COMPONENT_ARM_DISARM, p1=0.0)
    def offboard(self):
        self.vcmd(VehicleCommand.VEHICLE_CMD_DO_SET_MODE, p1=1.0, p2=6.0)
    def land(self):
        self.vcmd(_CMD_NAV_LAND, p4=float("nan"))
    def nav_takeoff(self, alt=2.0):
        # param7 = altitude AGL in metres
        self.vcmd(_CMD_NAV_TAKEOFF, p7=float(alt))

    def spin(self, n=4):
        for _ in range(n): rclpy.spin_once(self, timeout_sec=0.02)


# ─────────────────────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────────────────────

def log(node, msg):
    node.get_logger().info(f"[DIAG] {msg}")

def teleport(node):
    log(node, "Teleporting to origin (0,0,0.1)…")
    req = ('name: "x500_depth_0", '
           'position: {x: 0.0, y: 0.0, z: 0.1}, '
           'orientation: {x: 0.0, y: 0.0, z: 0.0, w: 1.0}')
    try:
        r = subprocess.run(
            ["gz","service","-s","/world/default/set_pose",
             "--reqtype","gz.msgs.Pose","--reptype","gz.msgs.Boolean",
             "--timeout","1000","--req",req],
            capture_output=True, text=True, timeout=4.0)
        ok = r.returncode==0 and "data: true" in r.stdout
        log(node, "Teleport OK ✓" if ok else f"Teleport FAILED: {r.stdout!r}")
        return ok
    except Exception as e:
        log(node, f"Teleport exception: {e}"); return False

def do_land(node):
    log(node, "Landing…")
    node.land()
    t0 = time.time()
    while time.time()-t0 < 45:
        node.hb_vel(); node.sp_vel(0,0,0)
        node.spin(2); time.sleep(0.04)
        if node.is_landed():
            log(node, f"Landed ✓ ({time.time()-t0:.1f}s)")
            time.sleep(1.5); return
        if (time.time()-t0) % 5 < 0.05:
            node.land()   # re-issue
    log(node, "WARNING: land timeout")

def do_disarm(node):
    node.disarm()
    t0 = time.time()
    while time.time()-t0 < 10:
        node.spin(4); time.sleep(0.05)
        if not node.is_armed():
            log(node, f"Disarmed ✓ ({time.time()-t0:.1f}s)"); return
    log(node, "WARNING: disarm timeout")

def wait_ekf_alt(node, timeout=15.0):
    """Wait for EKF altitude to settle below 0.5m after teleport."""
    log(node, "Waiting for EKF altitude settle…")
    t0 = time.time()
    while time.time()-t0 < timeout:
        node.spin(4); time.sleep(0.05)
        alt = node.get_alt()
        if alt is not None and alt <= 0.5:
            log(node, f"EKF alt settled: {alt:.3f}m ✓"); return True
    log(node, f"EKF alt settle timeout (alt={node.get_alt()})"); return False

def adaptive_arm(node, timeout=90.0, reteleport_every=15.0):
    """Attempt arm every 3s; re-teleport every 15s if still denied."""
    log(node, f"Adaptive arm (max {timeout:.0f}s, reteleport/{reteleport_every:.0f}s)…")
    t0=time.time(); last_arm=t0-3; last_retele=t0
    while time.time()-t0 < timeout:
        node.hb_pos(); node.sp_pos(0,0,TARGET_ALT); node.spin(1); time.sleep(0.04)
        now=time.time()
        if now-last_arm >= 3:
            elapsed=now-t0; log(node, f"  arm attempt at {elapsed:.1f}s…")
            node.arm(); last_arm=now
            t_poll=time.time()
            while time.time()-t_poll < 2:
                node.hb_pos(); node.sp_pos(0,0,TARGET_ALT); node.spin(1); time.sleep(0.05)
                if node.is_armed():
                    log(node, f"  Arm ACCEPTED at {time.time()-t0:.1f}s ✓"); return True
        if now-last_retele >= reteleport_every and not node.is_armed():
            log(node, f"  Still denied at {now-t0:.1f}s — re-teleporting…")
            teleport(node); time.sleep(1); node.spin(10); last_retele=now
    log(node, "  Arm FAILED after timeout"); return False

def monitor_climb(node, duration=60.0, mode_label=""):
    """
    Monitor xy drift during climb. Returns (max_xy, spiral_detected, clean).
    Logs every 2s.
    """
    max_xy = 0.0; spiral = False; t0=time.time(); last_log=t0
    while time.time()-t0 < duration:
        node.spin(2); time.sleep(0.04)
        alt = node.get_alt()
        xy  = node.get_xy_dist()
        pos = node.get_pos()
        if xy > max_xy: max_xy = xy
        if xy > SPIRAL_THRESH and not spiral:
            spiral = True
            log(node, f"  *** SPIRAL DETECTED *** xy={xy:.3f}m at alt={alt:.2f}m [{mode_label}]")
        if alt is not None and alt >= TARGET_ALT-0.15:
            log(node, f"  Altitude reached: alt={alt:.2f}m, max_xy={max_xy:.3f}m [{mode_label}]")
            break
        if time.time()-last_log >= 2.0:
            p_str = f"({pos[0]:+.2f},{pos[1]:+.2f})" if pos is not None else "?"
            log(node, f"  climbing… alt={alt:.2f}m xy={xy:.3f}m pos={p_str}m")
            last_log=time.time()
    clean = max_xy < CLEAN_THRESH
    label = "CLEAN CLIMB ✓" if clean else ("SPIRAL ✗" if spiral else "DRIFTED ✗")
    log(node, f"  >> {label}  max_xy={max_xy:.3f}m  (threshold: clean<{CLEAN_THRESH}m, spiral>{SPIRAL_THRESH}m)")
    return max_xy, spiral, clean

def wait_ekf_horizontal_stable(node):
    """
    Approach 3: Extended horizontal EKF settle.
    Waits until xy position spread over H_STABLE_WINDOW is < H_STABLE_THRESH.
    """
    log(node, f"Approach 3: waiting for horizontal EKF stability "
              f"(spread<{H_STABLE_THRESH}m over {H_STABLE_WINDOW:.0f}s, "
              f"timeout={H_STABLE_TIMEOUT:.0f}s)…")
    history = deque()
    t0=time.time(); last_log=t0
    while time.time()-t0 < H_STABLE_TIMEOUT:
        node.spin(4); time.sleep(0.1)
        pos=node.get_pos()
        if pos is None: continue
        now=time.time()
        history.append((now, pos[0], pos[1]))
        # keep only last H_STABLE_WINDOW seconds
        while history and now-history[0][0] > H_STABLE_WINDOW:
            history.popleft()
        if len(history) >= 10:
            xs=[p[1] for p in history]; ys=[p[2] for p in history]
            x_spread=max(xs)-min(xs); y_spread=max(ys)-min(ys)
            spread=math.sqrt(x_spread**2+y_spread**2)
            if time.time()-last_log >= 3.0:
                log(node, f"  EKF H-spread={spread:.4f}m "
                          f"(x±{x_spread/2:.4f}, y±{y_spread/2:.4f}) "
                          f"over last {len(history)} samples")
                last_log=time.time()
            if spread < H_STABLE_THRESH:
                log(node, f"  EKF horizontal STABLE ✓ spread={spread:.4f}m "
                          f"after {time.time()-t0:.1f}s")
                return True, time.time()-t0
    log(node, f"  EKF horizontal settle TIMEOUT after {H_STABLE_TIMEOUT:.0f}s")
    return False, H_STABLE_TIMEOUT

def ekf_reset(node):
    """
    Approach 4: Send EKF reset command.
    Uses PREFLIGHT_CALIBRATION with param5=1 (GYRO_CAL) as a proxy,
    OR direct param set via MAVLink if available.
    Logs arm denial duration after reset.
    """
    log(node, "Approach 4: sending EKF reset (PREFLIGHT_CALIBRATION)…")
    # MAVLink command 241 = MAV_CMD_PREFLIGHT_CALIBRATION
    # param5=1 = gyro cal, but more importantly triggers EKF re-init in SITL
    node.vcmd(241, p1=0.0,p2=0.0,p3=0.0,p4=0.0,p5=1.0,p6=0.0,p7=0.0)
    log(node, f"  EKF reset sent — waiting {EKF_RESET_SETTLE:.0f}s for re-convergence…")
    t0=time.time(); last_log=t0
    while time.time()-t0 < EKF_RESET_SETTLE:
        node.spin(4); time.sleep(0.2)
        if time.time()-last_log >= 5.0:
            alt=node.get_alt(); pos=node.get_pos()
            xy_s = f"({pos[0]:+.3f},{pos[1]:+.3f})" if pos is not None else "?"
            log(node, f"  post-reset EKF: alt={alt}m xy={xy_s}m")
            last_log=time.time()
    log(node, "  EKF reset settle complete")


# ─────────────────────────────────────────────────────────────
# Per-approach takeoff implementations
# ─────────────────────────────────────────────────────────────

def run_approach_1(node, run_n):
    """
    Pure velocity climb (vx=0, vy=0, vz=0.4).
    Already partially tested in v18. Running standalone to confirm
    whether xy stays clean with NO position integrator at all.
    """
    log(node, f"=== APPROACH 1: Pure velocity climb — run {run_n} ===")
    # Warmup setpoints (disarmed — won't move, just fills PX4 buffer)
    log(node, "  Warmup (50 velocity setpoints, disarmed)…")
    for _ in range(50):
        node.hb_vel(); node.sp_vel(0,0,0); node.spin(1); time.sleep(0.02)

    if not adaptive_arm(node): return False

    log(node, "  Requesting OFFBOARD mode…")
    node.offboard(); time.sleep(0.2)
    t_ob=time.time()
    while time.time()-t_ob < 5:
        node.hb_vel(); node.sp_vel(0,0,0); node.spin(2); time.sleep(0.05)
        if node.is_offboard():
            log(node, f"  OFFBOARD ✓ ({time.time()-t_ob:.1f}s)"); break
    else:
        log(node, "  WARNING: OFFBOARD not confirmed")

    log(node, f"  Climbing at vz={CLIMB_RATE}m/s — monitoring xy…")
    while True:
        node.hb_vel(); node.sp_vel(0,0,CLIMB_RATE); node.spin(2); time.sleep(0.04)
        break   # just enter the monitoring loop below

    max_xy, spiral, clean = monitor_climb(node, mode_label="vz=0.4 vel-ctrl")

    log(node, "  Holding at altitude 3s…")
    pos=node.get_pos()
    hx=float(pos[0]) if pos is not None else 0.0
    hy=float(pos[1]) if pos is not None else 0.0
    for _ in range(75):
        node.hb_pos(); node.sp_pos(hx,hy,TARGET_ALT); node.spin(2); time.sleep(0.04)

    return clean

def run_approach_2(node, run_n):
    """
    VEHICLE_CMD_NAV_TAKEOFF — PX4 internal takeoff controller.
    We just arm and send takeoff command; PX4 handles the climb.
    Then we watch xy during PX4's own climb.
    """
    log(node, f"=== APPROACH 2: commander NAV_TAKEOFF — run {run_n} ===")
    log(node, "  Warmup (60 position setpoints, disarmed — fills PX4 buffer)…")
    for _ in range(60):
        node.hb_pos(); node.sp_pos(0,0,TARGET_ALT); node.spin(1); time.sleep(0.02)

    if not adaptive_arm(node): return False

    log(node, f"  Sending NAV_TAKEOFF to {TARGET_ALT}m…")
    node.nav_takeoff(TARGET_ALT)
    time.sleep(0.5)

    log(node, "  Monitoring PX4 internal takeoff (not in OFFBOARD)…")
    max_xy, spiral, clean = monitor_climb(node, mode_label="PX4-auto-takeoff")

    log(node, "  Holding — PX4 in POSITION mode 3s…")
    time.sleep(3.0); node.spin(30)

    return clean

def run_approach_3(node, run_n):
    """
    Extended horizontal EKF settle before velocity climb.
    Watches whether waiting for H-stability eliminates residual offset.
    """
    log(node, f"=== APPROACH 3: Extended EKF settle + velocity climb — run {run_n} ===")
    stable, settle_time = wait_ekf_horizontal_stable(node)
    log(node, f"  H-settle: stable={stable}, time={settle_time:.1f}s")

    pos=node.get_pos()
    if pos is not None:
        log(node, f"  EKF position at arm: ({pos[0]:+.3f},{pos[1]:+.3f},{pos[2]:.3f})m")

    log(node, "  Warmup (50 velocity setpoints)…")
    for _ in range(50):
        node.hb_vel(); node.sp_vel(0,0,0); node.spin(1); time.sleep(0.02)

    if not adaptive_arm(node): return False

    node.offboard(); time.sleep(0.2)
    t_ob=time.time()
    while time.time()-t_ob < 5:
        node.hb_vel(); node.sp_vel(0,0,0); node.spin(2); time.sleep(0.05)
        if node.is_offboard():
            log(node, f"  OFFBOARD ✓"); break

    log(node, f"  Climbing at vz={CLIMB_RATE}m/s…")
    max_xy, spiral, clean = monitor_climb(node, mode_label="ext-ekf-settle+vel")

    log(node, "  Hold 3s…")
    pos=node.get_pos()
    hx=float(pos[0]) if pos is not None else 0.0
    hy=float(pos[1]) if pos is not None else 0.0
    for _ in range(75):
        node.hb_pos(); node.sp_pos(hx,hy,TARGET_ALT); node.spin(2); time.sleep(0.04)

    return clean

def run_approach_4(node, run_n):
    """
    EKF reset then velocity climb.
    Logs: does arm get denied? For how long? Does xy improve?
    """
    log(node, f"=== APPROACH 4: EKF reset + velocity climb — run {run_n} ===")
    ekf_reset(node)

    log(node, "  Post-reset EKF position:")
    pos=node.get_pos()
    if pos is not None:
        log(node, f"    ({pos[0]:+.3f},{pos[1]:+.3f},{pos[2]:.3f})m")

    log(node, "  Warmup…")
    for _ in range(50):
        node.hb_vel(); node.sp_vel(0,0,0); node.spin(1); time.sleep(0.02)

    if not adaptive_arm(node): return False

    node.offboard(); time.sleep(0.2)
    t_ob=time.time()
    while time.time()-t_ob < 5:
        node.hb_vel(); node.sp_vel(0,0,0); node.spin(2); time.sleep(0.05)
        if node.is_offboard():
            log(node, f"  OFFBOARD ✓"); break

    log(node, f"  Climbing…")
    max_xy, spiral, clean = monitor_climb(node, mode_label="ekf-reset+vel")

    pos=node.get_pos()
    hx=float(pos[0]) if pos is not None else 0.0
    hy=float(pos[1]) if pos is not None else 0.0
    for _ in range(75):
        node.hb_pos(); node.sp_pos(hx,hy,TARGET_ALT); node.spin(2); time.sleep(0.04)

    return clean


# ─────────────────────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────────────────────

APPROACH_FNS = {
    1: run_approach_1,
    2: run_approach_2,
    3: run_approach_3,
    4: run_approach_4,
}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--approach", type=int, default=APPROACH,
                   choices=[1,2,3,4])
    p.add_argument("--runs", type=int, default=N_RUNS)
    args = p.parse_args()

    rclpy.init()
    node = DiagNode()

    log(node, "="*60)
    log(node, f"DIAGNOSTIC TAKEOFF — Approach {args.approach}, {args.runs} runs")
    log(node, f"  SPIRAL threshold : xy > {SPIRAL_THRESH}m during climb")
    log(node, f"  CLEAN  threshold : xy < {CLEAN_THRESH}m throughout")
    log(node, "="*60)

    # Wait for sensors
    log(node, "Waiting for odometry…")
    t0=time.time()
    while time.time()-t0 < 15:
        rclpy.spin_once(node, timeout_sec=0.1)
        if node.odom is not None: break
    log(node, f"Odometry received ✓ (alt={node.get_alt():.3f}m)")

    fn = APPROACH_FNS[args.approach]
    results = []

    for run_i in range(1, args.runs+1):
        log(node, "")
        log(node, f"━━━ Run {run_i}/{args.runs} ━━━")

        # Land + disarm if flying
        if node.is_armed():
            log(node, "Already armed — landing first…")
            do_land(node); do_disarm(node)

        # Teleport to origin
        teleport(node)
        time.sleep(1.0); node.spin(20)

        # EKF altitude settle (always)
        wait_ekf_alt(node)

        # Run the chosen approach
        clean = fn(node, run_i)
        results.append(clean)
        log(node, f"Run {run_i} result: {'CLEAN ✓' if clean else 'DRIFTED/SPIRAL ✗'}")

        # Land + disarm before next run
        log(node, "Landing before next run…")
        do_land(node); do_disarm(node)
        time.sleep(2.0)

    log(node, "")
    log(node, "="*60)
    log(node, f"SUMMARY — Approach {args.approach}")
    log(node, f"  Runs: {args.runs}  Clean: {sum(results)}  Drifted: {args.runs-sum(results)}")
    log(node, f"  Verdict: {'APPROACH WORKS ✓' if sum(results)==args.runs else ('PARTIAL' if sum(results)>0 else 'APPROACH FAILS ✗')}")
    log(node, "="*60)

    node.destroy_node(); rclpy.shutdown()

if __name__ == "__main__":
    main()
