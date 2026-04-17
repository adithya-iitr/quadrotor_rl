"""
evaluate.py  –  Load a trained SAC/PPO model and run evaluation episodes
=========================================================================
Usage:
    python evaluate.py --model rl_models/sac_final.zip \\
                       --vecnorm rl_models/sac_vecnorm.pkl \\
                       --episodes 20 \\
                       --goal 5.0 0.0 2.0
"""

import argparse
import time
from pathlib import Path
from typing import Optional

import numpy as np
import rclpy

from stable_baselines3 import SAC, PPO
from stable_baselines3.common.vec_env import DummyVecEnv, VecNormalize

from quadrotor_rl.env import QuadrotorEnv


ROOT       = Path(__file__).resolve().parents[3]
MODELS_DIR = ROOT / 'rl_models'


def parse_args():
    p = argparse.ArgumentParser(description='Evaluate a trained quadrotor RL agent')
    p.add_argument('--model',    type=str, required=True,
                   help='Path to model .zip')
    p.add_argument('--vecnorm',  type=str, default=None,
                   help='Path to VecNormalize .pkl (optional)')
    p.add_argument('--algo',     type=str, default='sac', choices=['sac', 'ppo'])
    p.add_argument('--episodes', type=int, default=10)
    p.add_argument('--goal',     type=float, nargs=3, default=[5.0, 0.0, 2.0],
                   metavar=('X', 'Y', 'Z'))
    p.add_argument('--deterministic', action='store_true', default=True)
    return p.parse_args()


def make_eval_env(goal, vecnorm_path: Optional[str] = None):
    env = DummyVecEnv([lambda: QuadrotorEnv(goal=tuple(goal))])
    if vecnorm_path:
        env = VecNormalize.load(vecnorm_path, env)
        env.training   = False
        env.norm_reward = False
    return env


def run_evaluation(args):
    if not rclpy.ok():
        rclpy.init()

    AlgoCls = SAC if args.algo == 'sac' else PPO
    env     = make_eval_env(args.goal, args.vecnorm)
    model   = AlgoCls.load(args.model, env=env)

    print(f'\n{"="*55}')
    print(f'  Model       : {args.model}')
    print(f'  Algorithm   : {args.algo.upper()}')
    print(f'  Goal        : {args.goal}')
    print(f'  Episodes    : {args.episodes}')
    print(f'  Deterministic: {args.deterministic}')
    print(f'{"="*55}\n')

    results = []

    for ep in range(args.episodes):
        obs   = env.reset()
        done  = False
        ep_reward    = 0.0
        ep_steps     = 0
        goal_reached = False
        collision    = False
        t_start      = time.time()

        while not done:
            action, _ = model.predict(obs, deterministic=args.deterministic)
            obs, reward, done, info = env.step(action)
            ep_reward += float(reward[0])
            ep_steps  += 1

            if isinstance(info, list):
                info = info[0]
            if info.get('goal_reached'):
                goal_reached = True
            if info.get('collision'):
                collision = True

        ep_time = time.time() - t_start

        result = {
            'episode':      ep + 1,
            'reward':       round(ep_reward, 2),
            'steps':        ep_steps,
            'goal_reached': goal_reached,
            'collision':    collision,
            'time_s':       round(ep_time, 1),
        }
        results.append(result)

        status = ('✓ GOAL' if goal_reached
                  else '✗ CRASH' if collision
                  else '— TIMEOUT')
        print(f'  EP {ep+1:3d}  {status:10s}  '
              f'reward={ep_reward:8.1f}  steps={ep_steps:5d}  '
              f't={ep_time:.1f}s')

    # ── Summary ──────────────────────────────────
    rewards       = [r['reward'] for r in results]
    success_rate  = sum(r['goal_reached'] for r in results) / len(results)
    collision_rate = sum(r['collision'] for r in results) / len(results)

    print(f'\n{"─"*55}')
    print(f'  Success rate  : {success_rate*100:.1f}%')
    print(f'  Collision rate: {collision_rate*100:.1f}%')
    print(f'  Reward  mean  : {np.mean(rewards):.1f} ± {np.std(rewards):.1f}')
    print(f'  Reward  range : [{min(rewards):.1f}, {max(rewards):.1f}]')
    print(f'{"─"*55}\n')

    env.close()
    return results


if __name__ == '__main__':
    args = parse_args()
    run_evaluation(args)
