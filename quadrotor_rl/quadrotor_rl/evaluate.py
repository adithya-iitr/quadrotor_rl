"""
eval.py — Deterministic policy evaluation
==========================================
Runs the trained policy with no exploration noise and reports
goal reaching rate, path quality, and obstacle statistics.

Usage
  python eval.py --model ~/lbp_ws/rl_models/sac_final.zip
  python eval.py --model ~/lbp_ws/rl_models/sac_final.zip --episodes 20
  python eval.py --model ~/lbp_ws/rl_models/sac_final.zip --has-obstacles
"""

import argparse
import time
from pathlib import Path

import numpy as np
import rclpy

from stable_baselines3 import SAC
from stable_baselines3.common.monitor import Monitor

from quadrotor_rl.env import QuadrotorEnv

MODELS_DIR = Path.home() / 'lbp_ws' / 'rl_models'


def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument('--model',         default=str(MODELS_DIR / 'sac_final.zip'))
    p.add_argument('--goal',          type=float, nargs=3, default=[5.0, 3.0, 2.0])
    p.add_argument('--episodes',      type=int,   default=20)
    p.add_argument('--has-obstacles', action='store_true', default=False)
    return p.parse_args()


def main():
    args = parse_args()

    if not rclpy.ok():
        rclpy.init()

    print()
    print('=' * 60)
    print(f'  Quadrotor RL — Deterministic Evaluation')
    print(f'  Model    : {args.model}')
    print(f'  Goal     : {tuple(args.goal)}')
    print(f'  Episodes : {args.episodes}')
    print(f'  Obstacles: {"YES" if args.has_obstacles else "NO"}')
    print(f'  Mode     : deterministic (no exploration noise)')
    print('=' * 60)

    env = Monitor(
        QuadrotorEnv(
            goal=tuple(args.goal),
            has_obstacles=args.has_obstacles,
        ),
        str(MODELS_DIR / 'eval_monitor')
    )

    model = SAC.load(args.model, env=env)
    print(f'\nModel loaded ✓\n')

    # ── Per-episode stats ──────────────────────────────────────
    results = []

    for ep in range(1, args.episodes + 1):
        obs, _ = env.reset()
        done = truncated = False
        ep_reward    = 0.0
        ep_steps     = 0
        min_obstacle = 12.0
        final_dist   = None
        outcome      = 'timeout'

        while not (done or truncated):
            action, _ = model.predict(obs, deterministic=True)
            obs, reward, done, truncated, info = env.step(action)
            ep_reward    += reward
            ep_steps     += 1
            min_obstacle  = min(min_obstacle, float(info.get('min_obs', 12.0)))

        final_dist = float(info.get('dist', 0.0))

        if info.get('goal_reached'):
            outcome = 'GOAL REACHED'
        elif info.get('actual_crash'):
            outcome = 'CRASH'
        elif info.get('early_collision'):
            outcome = 'near-crash'
        elif info.get('inverted'):
            outcome = 'flipped'
        elif info.get('alt_violation'):
            outcome = 'alt violation'
        else:
            outcome = 'timeout'

        results.append({
            'reward':   ep_reward,
            'steps':    ep_steps,
            'dist':     final_dist,
            'min_obs':  min_obstacle,
            'outcome':  outcome,
        })

        print(f'  ep {ep:3d}  reward={ep_reward:+7.1f}  '
              f'steps={ep_steps:4d}  dist={final_dist:.2f}m  '
              f'nearest={min_obstacle:.2f}m  {outcome}')

    # ── Summary ────────────────────────────────────────────────
    n           = len(results)
    n_goal      = sum(1 for r in results if r['outcome'] == 'GOAL REACHED')
    n_crash     = sum(1 for r in results if 'crash' in r['outcome'].lower()
                      or 'near' in r['outcome'])
    n_timeout   = sum(1 for r in results if r['outcome'] == 'timeout')
    avg_reward  = float(np.mean([r['reward']  for r in results]))
    avg_dist    = float(np.mean([r['dist']    for r in results]))
    avg_nearest = float(np.mean([r['min_obs'] for r in results]))
    avg_steps   = float(np.mean([r['steps']   for r in results]))

    goal_rewards = [r['reward'] for r in results if r['outcome'] == 'GOAL REACHED']
    goal_steps   = [r['steps']  for r in results if r['outcome'] == 'GOAL REACHED']

    print()
    print('=' * 60)
    print(f'  EVALUATION SUMMARY  ({n} episodes, deterministic)')
    print('-' * 60)
    print(f'  Goal reached     : {n_goal}/{n}  ({100*n_goal/n:.1f}%)')
    print(f'  Crashed/near     : {n_crash}/{n}  ({100*n_crash/n:.1f}%)')
    print(f'  Timed out        : {n_timeout}/{n}  ({100*n_timeout/n:.1f}%)')
    print(f'  Avg reward       : {avg_reward:+.1f}')
    print(f'  Avg final dist   : {avg_dist:.2f}m')
    print(f'  Avg nearest obs  : {avg_nearest:.2f}m')
    print(f'  Avg episode len  : {avg_steps:.0f} steps')
    if goal_rewards:
        print(f'  Avg reward (goal): {float(np.mean(goal_rewards)):+.1f}')
        print(f'  Avg steps (goal) : {float(np.mean(goal_steps)):.0f}')
    print('=' * 60)

    env.close()


if __name__ == '__main__':
    main()
