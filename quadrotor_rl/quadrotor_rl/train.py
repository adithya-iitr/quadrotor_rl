"""
train.py  —  SAC training (v7: production, no PCA, obstacle-world support)
============================================================================

Usage
  python train.py --algo sac --goal 5.0 3.0 2.0
  python train.py --algo sac --goal 5.0 3.0 2.0 --has-obstacles
  python train.py --resume path/to/model.zip
"""

import os
import sys
import time
import argparse
import yaml
from pathlib import Path
from collections import deque

import numpy as np
import rclpy

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

import gymnasium as gym

from stable_baselines3 import SAC, PPO
from stable_baselines3.common.callbacks import (
    CheckpointCallback, CallbackList, BaseCallback)
from stable_baselines3.common.monitor import Monitor

from quadrotor_rl.env import QuadrotorEnv, OBS_DIM, ACT_DIM
from quadrotor_rl.env import TakeoffFailedError

ROOT       = Path(__file__).resolve().parents[3]
MODELS_DIR = ROOT / 'rl_models'
CKPT_DIR   = MODELS_DIR / 'checkpoints'
TB_DIR     = MODELS_DIR / 'tb_logs'
CFG_DIR    = MODELS_DIR / 'configs'
PLOT_DIR   = MODELS_DIR / 'plots'

for d in [CKPT_DIR, TB_DIR, CFG_DIR, PLOT_DIR]:
    d.mkdir(parents=True, exist_ok=True)

DEFAULT_TIMESTEPS   = 300_000
DEFAULT_LEARN_START = 5_000
DEFAULT_BUFFER      = 100_000
CHECKPOINT_FREQ     = 10_000


SAC_HPARAMS = dict(
    learning_rate          = 3e-4,
    buffer_size            = DEFAULT_BUFFER,
    learning_starts        = DEFAULT_LEARN_START,
    batch_size             = 512,
    tau                    = 0.005,
    gamma                  = 0.99,
    train_freq             = 1,
    gradient_steps         = 4,
    ent_coef               = 'auto',
    target_update_interval = 1,
    target_entropy         = 'auto',
    use_sde                = True,
    sde_sample_freq        = 64,
    policy_kwargs          = dict(
        net_arch           = [512, 512],
        log_std_init       = -3,
    ),
    verbose                = 0,
    tensorboard_log        = str(TB_DIR),
)

PPO_HPARAMS = dict(
    learning_rate  = 3e-4,
    n_steps        = 512,
    batch_size     = 64,
    n_epochs       = 10,
    gamma          = 0.99,
    gae_lambda     = 0.95,
    clip_range     = 0.2,
    ent_coef       = 0.01,
    vf_coef        = 0.5,
    max_grad_norm  = 0.5,
    policy_kwargs  = dict(net_arch=dict(pi=[512, 512], vf=[512, 512])),
    verbose        = 0,
    tensorboard_log= str(TB_DIR),
)


class EpisodeLogCallback(BaseCallback):

    def __init__(self):
        super().__init__(verbose=0)
        self.episodes   = []
        self.rewards    = []
        self.dists      = []
        self.lengths    = []
        self.min_obs    = []
        self.goal_eps   = []
        self.crash_eps  = []
        self.invert_eps = []

    def _on_step(self):
        for info in self.locals.get('infos', []):
            if 'episode' in info:
                ep_info = info['episode']
                r, l    = float(ep_info['r']), int(ep_info['l'])
                ep_num  = len(self.rewards) + 1

                self.episodes.append(ep_num)
                self.rewards.append(r)
                self.lengths.append(l)
                self.dists.append(float(info.get('dist', 0.0)))
                self.min_obs.append(float(info.get('min_obs', 0.0)))

                if info.get('goal_reached'):
                    outcome = 'REACHED GOAL  '
                    self.goal_eps.append(ep_num)
                elif info.get('collision'):
                    outcome = 'crashed       '
                    self.crash_eps.append(ep_num)
                elif info.get('inverted'):
                    outcome = 'flipped over  '
                    self.invert_eps.append(ep_num)
                elif info.get('alt_violation'):
                    outcome = 'altitude fail '
                else:
                    outcome = 'timed out     '

                mean20 = float(np.mean(self.rewards[-20:]))
                print(f'  ep {ep_num:3d}  '
                      f'reward={r:+7.1f}  (avg20={mean20:+7.1f})  '
                      f'steps={l:4d}  {outcome}  '
                      f'dist={self.dists[-1]:4.2f}m  '
                      f'nearest={self.min_obs[-1]:4.2f}m')
        return True


def save_summary_plot(logger, path: Path):
    if len(logger.episodes) < 2:
        print('  Too few episodes to plot')
        return

    fig = plt.figure(figsize=(12, 10), facecolor='#0f0f1a')
    gs  = plt.gridspec.GridSpec(4, 1, hspace=0.5,
                                top=0.92, bottom=0.06,
                                left=0.08, right=0.97)

    ax_r = fig.add_subplot(gs[0])
    ax_d = fig.add_subplot(gs[1])
    ax_l = fig.add_subplot(gs[2])
    ax_o = fig.add_subplot(gs[3])

    def rolling(data, win=20):
        return [float(np.mean(data[max(0, i-win+1):i+1]))
                for i in range(len(data))]

    ax_r.plot(logger.episodes, logger.rewards,
              color='#8ecae6', alpha=0.35, linewidth=0.8, label='episode')
    ax_r.plot(logger.episodes, rolling(logger.rewards),
              color='#ffb703', linewidth=2.2, label='avg20')
    for ep in logger.goal_eps:
        ax_r.axvline(ep, color='#06d6a0', alpha=0.4, linewidth=0.7, linestyle='--')
    for ep in logger.crash_eps:
        ax_r.axvline(ep, color='#ef476f', alpha=0.15, linewidth=0.5, linestyle=':')
    ax_r.set_ylabel('Reward', color='#caf0f8')
    ax_r.set_title('Reward  (green=goal, red=crash)', color='#caf0f8', fontsize=11)
    ax_r.legend(loc='upper left', fontsize=8, facecolor='#1a1a2e', labelcolor='#caf0f8')

    ax_d.plot(logger.episodes, logger.dists,
              color='#a8dadc', alpha=0.4, linewidth=0.8)
    ax_d.plot(logger.episodes, rolling(logger.dists),
              color='#f4a261', linewidth=2.2)
    ax_d.axhline(1.0, color='#06d6a0', linewidth=1.0, linestyle='--')
    ax_d.set_ylabel('Dist to goal (m)', color='#caf0f8')
    ax_d.set_title('Final distance to goal', color='#caf0f8', fontsize=11)

    ax_l.plot(logger.episodes, logger.lengths,
              color='#c77dff', alpha=0.4, linewidth=0.8)
    ax_l.plot(logger.episodes, rolling(logger.lengths),
              color='#e0aaff', linewidth=2.2)
    ax_l.set_ylabel('Steps', color='#caf0f8')
    ax_l.set_title('Episode length', color='#caf0f8', fontsize=11)

    ax_o.plot(logger.episodes, logger.min_obs,
              color='#ffadad', alpha=0.4, linewidth=0.8)
    ax_o.plot(logger.episodes, rolling(logger.min_obs),
              color='#ff6b6b', linewidth=2.2)
    ax_o.axhline(0.60, color='#ef476f', linewidth=1.0, linestyle='--',
                 label='early crash threshold')
    ax_o.set_ylabel('Obstacle dist (m)', color='#caf0f8')
    ax_o.set_xlabel('Episode', color='#caf0f8')
    ax_o.set_title('Closest obstacle at episode end', color='#caf0f8', fontsize=11)
    ax_o.legend(loc='upper left', fontsize=8, facecolor='#1a1a2e', labelcolor='#caf0f8')

    for ax in [ax_r, ax_d, ax_l, ax_o]:
        ax.set_facecolor('#1a1a2e')
        ax.tick_params(colors='#8d99ae', labelsize=8)
        for s in ['top', 'right']: ax.spines[s].set_visible(False)
        for s in ['bottom', 'left']: ax.spines[s].set_color('#444')
        ax.grid(True, color='#2a2a3e', linewidth=0.5)
        ax.set_xlim(left=1)

    n  = len(logger.episodes)
    ng = len(logger.goal_eps)
    nc = len(logger.crash_eps)
    fig.suptitle(
        f'Quadrotor RL  │  {n} episodes  │  '
        f'goals {ng} ({100*ng/n:.0f}%)  │  crashes {nc} ({100*nc/n:.0f}%)',
        color='#caf0f8', fontsize=13, fontweight='bold'
    )

    plt.savefig(path, dpi=120, bbox_inches='tight', facecolor='#0f0f1a')
    plt.close(fig)
    print(f'  Plot saved: {path}')


def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument('--algo',            default='sac', choices=['sac', 'ppo'])
    p.add_argument('--resume',          default=None)
    p.add_argument('--timesteps',       type=int,   default=DEFAULT_TIMESTEPS)
    p.add_argument('--goal',            type=float, nargs=3, default=[5.0, 0.0, 2.0])
    p.add_argument('--seed',            type=int,   default=42)
    p.add_argument('--learning-starts', type=int,   default=None)
    p.add_argument('--buffer-size',     type=int,   default=None)
    p.add_argument('--random-goal',     action='store_true')
    p.add_argument('--has-obstacles',   action='store_true', default=False,
                   help='Enable obstacle-world reset (Tier 1 rise+translate)')
    return p.parse_args()


def main():
    args = parse_args()
    if not rclpy.ok():
        rclpy.init()

    print()
    print('=' * 66)
    print(f'  Quadrotor RL training — v7 production mode')
    print(f'  Algorithm    : {args.algo.upper()}')
    print(f'  Goal         : {tuple(args.goal)}')
    print(f'  Obstacles    : {"YES" if args.has_obstacles else "NO (empty world)"}')
    print(f'  Total steps  : {args.timesteps:,}  (~{args.timesteps//100} episodes)')
    print(f'  Obs dims     : {OBS_DIM}D  (120 LIDAR + nav)')
    print(f'  Network      : [512, 512]')
    print(f'  SDE          : {"ON" if args.algo == "sac" else "N/A"}')
    print(f'  Models go to : {MODELS_DIR}')
    print('=' * 66)

    env = Monitor(
        QuadrotorEnv(
            goal=tuple(args.goal),
            random_goal=args.random_goal,
            has_obstacles=args.has_obstacles,
        ),
        str(MODELS_DIR / 'monitor_logs')
    )

    AlgoCls = SAC if args.algo == 'sac' else PPO
    hparams = dict(SAC_HPARAMS) if args.algo == 'sac' else dict(PPO_HPARAMS)
    if args.learning_starts is not None:
        hparams['learning_starts'] = args.learning_starts
    if args.buffer_size is not None:
        hparams['buffer_size'] = args.buffer_size

    if args.resume:
        print(f'Resuming from {args.resume}')
        model = AlgoCls.load(args.resume, env=env)
    else:
        model = AlgoCls('MlpPolicy', env, seed=args.seed, **hparams)

    cfg = {**hparams, 'goal': args.goal, 'seed': args.seed,
           'total_timesteps': args.timesteps,
           'has_obstacles': args.has_obstacles}
    cfg['policy_kwargs'] = str(cfg['policy_kwargs'])
    with open(CFG_DIR / f'{args.algo}_hparams.yaml', 'w') as f:
        yaml.dump(cfg, f)

    plot_path = PLOT_DIR / 'training_summary.png'
    print(f'\nStarting training. Summary plot: {plot_path}')
    print(f'TensorBoard:  tensorboard --logdir {TB_DIR}')
    print(f'Press Ctrl+C to stop early — model + plot still saved.\n')

    episode_logger = EpisodeLogCallback()
    callbacks = CallbackList([
        episode_logger,
        CheckpointCallback(
            save_freq=CHECKPOINT_FREQ,
            save_path=str(CKPT_DIR),
            name_prefix=f'quadrotor_{args.algo}',
            save_replay_buffer=(args.algo == 'sac'),
            verbose=0,
        ),
    ])

    t0 = time.time()
    try:
        model.learn(
            total_timesteps     = args.timesteps,
            callback            = callbacks,
            reset_num_timesteps = (args.resume is None),
            progress_bar        = True,
        )
    except KeyboardInterrupt:
        print('\nTraining stopped by user.')
    except TakeoffFailedError as e:
        print(f'\nTakeoffFailedError: {e}')
        print('Saving model before exit...')

    final = str(MODELS_DIR / f'{args.algo}_final')
    model.save(final)
    print(f'\n✓ Model saved to  {final}.zip')
    print(f'✓ Training took  {(time.time()-t0)/60:.1f} minutes')
    print(f'\nGenerating summary plot...')
    save_summary_plot(episode_logger, plot_path)

    n = len(episode_logger.rewards)
    if n > 0:
        ng = len(episode_logger.goal_eps)
        nc = len(episode_logger.crash_eps)
        ni = len(episode_logger.invert_eps)
        print()
        print('-' * 66)
        print(f'  SUMMARY')
        print(f'    Episodes         : {n}')
        print(f'    Goal reached     : {ng} ({100*ng/n:.1f}%)')
        print(f'    Crashed          : {nc} ({100*nc/n:.1f}%)')
        print(f'    Flipped          : {ni} ({100*ni/n:.1f}%)')
        print(f'    Avg reward       : {float(np.mean(episode_logger.rewards)):+.1f}')
        print(f'    Last 20 avg      : {float(np.mean(episode_logger.rewards[-20:])):+.1f}')
        print('-' * 66)

    env.close()


if __name__ == '__main__':
    main()
