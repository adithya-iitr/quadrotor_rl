"""
train.py  —  SAC / PPO training loop
======================================
Usage:
    python train.py --algo sac --goal 5.0 0.0 2.0
    python train.py --algo sac --resume rl_models/checkpoints/quadrotor_sac_20000_steps.zip
    python train.py --algo ppo --timesteps 200000
"""

import os
import sys
import time
import argparse
import yaml
from pathlib import Path

import numpy as np
import rclpy

import matplotlib
matplotlib.use('Agg')          # non-interactive — saves to file, no GUI needed
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

from stable_baselines3 import SAC, PPO
from stable_baselines3.common.callbacks import (
    CheckpointCallback, CallbackList, BaseCallback)
from stable_baselines3.common.monitor import Monitor

from quadrotor_rl.env import QuadrotorEnv

# ─────────────────────────────────────────────────────────────
# Paths
# ─────────────────────────────────────────────────────────────
ROOT       = Path(__file__).resolve().parents[3]
MODELS_DIR = ROOT / 'rl_models'
CKPT_DIR   = MODELS_DIR / 'checkpoints'
TB_DIR     = MODELS_DIR / 'tb_logs'
CFG_DIR    = MODELS_DIR / 'configs'
PLOT_DIR   = MODELS_DIR / 'plots'

for d in [CKPT_DIR, TB_DIR, CFG_DIR, PLOT_DIR]:
    d.mkdir(parents=True, exist_ok=True)

# ─────────────────────────────────────────────────────────────
# Hyperparameters
# ─────────────────────────────────────────────────────────────
SAC_HPARAMS = dict(
    learning_rate          = 3e-4,
    buffer_size            = 100_000,
    learning_starts        = 500,
    batch_size             = 256,
    tau                    = 0.005,
    gamma                  = 0.99,
    train_freq             = 1,
    gradient_steps         = 1,
    ent_coef               = 'auto',
    target_update_interval = 1,
    target_entropy         = 'auto',
    policy_kwargs          = dict(net_arch=[256, 256]),
    verbose                = 1,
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
    policy_kwargs  = dict(net_arch=[dict(pi=[256, 256], vf=[256, 256])]),
    verbose        = 1,
    tensorboard_log= str(TB_DIR),
)

TOTAL_TIMESTEPS = 500_000
CHECKPOINT_FREQ = 10_000


# ─────────────────────────────────────────────────────────────
# Live plot renderer
# ─────────────────────────────────────────────────────────────

class TrainingPlotter:
    """
    Saves a training progress chart to disk every N episodes.
    Opens automatically in your file manager or you can watch
    the file update with any image viewer.

    Chart layout (3 panels):
      Top    — episode reward + rolling mean20
      Middle — distance to goal at episode end
      Bottom — episode length (steps)
    """

    SAVE_EVERY = 5   # re-render every 5 episodes

    def __init__(self, save_path: Path):
        self.path         = save_path
        self.episodes     = []
        self.rewards      = []
        self.dists        = []
        self.lengths      = []
        self.goal_eps     = []   # episode numbers where goal was reached
        self.crash_eps    = []

    def record(self, ep_num, reward, dist, length,
               goal_reached=False, crashed=False):
        self.episodes.append(ep_num)
        self.rewards.append(reward)
        self.dists.append(dist)
        self.lengths.append(length)
        if goal_reached:
            self.goal_eps.append(ep_num)
        if crashed:
            self.crash_eps.append(ep_num)

        if ep_num % self.SAVE_EVERY == 0:
            self._render()

    def _rolling_mean(self, data, window=20):
        out = []
        for i in range(len(data)):
            s = max(0, i - window + 1)
            out.append(np.mean(data[s:i+1]))
        return out

    def _render(self):
        if len(self.episodes) < 2:
            return

        fig = plt.figure(figsize=(12, 9), facecolor='#0f0f1a')
        gs  = gridspec.GridSpec(3, 1, hspace=0.45,
                                top=0.91, bottom=0.07,
                                left=0.08, right=0.97)

        ax_r = fig.add_subplot(gs[0])
        ax_d = fig.add_subplot(gs[1])
        ax_l = fig.add_subplot(gs[2])

        style = dict(color='#8ecae6', alpha=0.35, linewidth=0.8)
        mean_style = dict(color='#ffb703', linewidth=2.0, label='mean-20')

        # ── reward panel ──────────────────────────────────────
        ax_r.plot(self.episodes, self.rewards, **style, label='episode')
        ax_r.plot(self.episodes, self._rolling_mean(self.rewards),
                  **mean_style)
        # mark goals and crashes
        for ep in self.goal_eps:
            idx = self.episodes.index(ep)
            ax_r.axvline(ep, color='#06d6a0', alpha=0.5,
                         linewidth=0.8, linestyle='--')
        for ep in self.crash_eps:
            idx = self.episodes.index(ep)
            ax_r.axvline(ep, color='#ef476f', alpha=0.3,
                         linewidth=0.6, linestyle=':')
        ax_r.set_ylabel('Reward', color='#caf0f8')
        ax_r.set_title('Episode Reward', color='#caf0f8',
                        fontsize=11, pad=6)
        ax_r.legend(loc='upper left', fontsize=8,
                    facecolor='#1a1a2e', labelcolor='#caf0f8')

        # ── distance panel ────────────────────────────────────
        ax_d.plot(self.episodes, self.dists,
                  color='#a8dadc', alpha=0.4, linewidth=0.8)
        ax_d.plot(self.episodes, self._rolling_mean(self.dists),
                  color='#f4a261', linewidth=2.0, label='mean-20')
        ax_d.axhline(0.5, color='#06d6a0', linewidth=1.0,
                     linestyle='--', label='goal radius')
        ax_d.set_ylabel('Dist to Goal (m)', color='#caf0f8')
        ax_d.set_title('Final Distance to Goal', color='#caf0f8',
                        fontsize=11, pad=6)
        ax_d.legend(loc='upper right', fontsize=8,
                    facecolor='#1a1a2e', labelcolor='#caf0f8')

        # ── episode length panel ──────────────────────────────
        ax_l.plot(self.episodes, self.lengths,
                  color='#c77dff', alpha=0.4, linewidth=0.8)
        ax_l.plot(self.episodes, self._rolling_mean(self.lengths),
                  color='#e0aaff', linewidth=2.0, label='mean-20')
        ax_l.set_ylabel('Steps', color='#caf0f8')
        ax_l.set_xlabel('Episode', color='#caf0f8')
        ax_l.set_title('Episode Length', color='#caf0f8',
                        fontsize=11, pad=6)
        ax_l.legend(loc='upper left', fontsize=8,
                    facecolor='#1a1a2e', labelcolor='#caf0f8')

        # shared style
        for ax in [ax_r, ax_d, ax_l]:
            ax.set_facecolor('#1a1a2e')
            ax.tick_params(colors='#8d99ae', labelsize=8)
            ax.spines['bottom'].set_color('#444')
            ax.spines['left'].set_color('#444')
            ax.spines['top'].set_visible(False)
            ax.spines['right'].set_visible(False)
            ax.grid(True, color='#2a2a3e', linewidth=0.5)
            ax.set_xlim(left=1)

        n_goals  = len(self.goal_eps)
        n_eps    = len(self.episodes)
        fig.suptitle(
            f'Quadrotor RL Training  |  '
            f'ep {n_eps}  |  '
            f'goals {n_goals}/{n_eps} ({100*n_goals/max(n_eps,1):.1f}%)',
            color='#caf0f8', fontsize=13, fontweight='bold'
        )

        plt.savefig(self.path, dpi=110, bbox_inches='tight',
                    facecolor='#0f0f1a')
        plt.close(fig)


# ─────────────────────────────────────────────────────────────
# Episode logger callback  (now also drives the plotter)
# ─────────────────────────────────────────────────────────────

class EpisodeLogCallback(BaseCallback):
    """
    Prints a one-line summary after every episode AND
    updates the training plot every 5 episodes.

    Plot is saved to:
        rl_models/plots/training_progress.png
    """

    def __init__(self, plot_path: Path):
        super().__init__(verbose=0)
        self._ep_rewards = []
        self._ep_lengths = []
        self._plotter    = TrainingPlotter(plot_path)

    def _on_step(self) -> bool:
        for info in self.locals.get('infos', []):
            if 'episode' in info:
                ep     = info['episode']
                r      = ep['r']
                l      = ep['l']
                self._ep_rewards.append(r)
                self._ep_lengths.append(l)
                ep_num = len(self._ep_rewards)
                mean_r = np.mean(self._ep_rewards[-20:])

                goal_reached = bool(info.get('goal_reached'))
                crashed      = bool(info.get('collision'))
                dist         = float(info.get('dist', 0.0))
                alt          = float(info.get('alt', 0.0))

                goal_tag  = 'GOAL ✓' if goal_reached else '       '
                crash_tag = 'CRASH' if crashed       else '     '

                print(f'  [ep {ep_num:4d}]  '
                      f'r={r:8.1f}  mean20={mean_r:8.1f}  '
                      f'steps={l:5d}  {goal_tag}  {crash_tag}  '
                      f'dist={dist:.2f}m  alt={alt:.2f}m')

                # update plot
                self._plotter.record(
                    ep_num, r, dist, l,
                    goal_reached=goal_reached,
                    crashed=crashed,
                )
        return True


# ─────────────────────────────────────────────────────────────
# CLI
# ─────────────────────────────────────────────────────────────

def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument('--algo',            default='sac', choices=['sac', 'ppo'])
    p.add_argument('--resume',          default=None)
    p.add_argument('--timesteps',       type=int,   default=TOTAL_TIMESTEPS)
    p.add_argument('--goal',            type=float, nargs=3, default=[5.0, 0.0, 2.0])
    p.add_argument('--seed',            type=int,   default=42)
    p.add_argument('--learning-starts', type=int,   default=None)
    p.add_argument('--buffer-size',     type=int,   default=None)
    return p.parse_args()


# ─────────────────────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────────────────────

def main():
    args = parse_args()

    if not rclpy.ok():
        rclpy.init()

    print(f'\n{"="*60}')
    print(f'  Algorithm  : {args.algo.upper()}')
    print(f'  Goal       : {args.goal}')
    print(f'  Timesteps  : {args.timesteps:,}')
    print(f'  Resume     : {args.resume}')
    print(f'  Models dir : {MODELS_DIR}')
    print(f'{"="*60}\n')

    raw_env   = QuadrotorEnv(goal=tuple(args.goal))
    train_env = Monitor(raw_env, str(MODELS_DIR / 'monitor_logs'))

    AlgoCls = SAC if args.algo == 'sac' else PPO
    hparams = dict(SAC_HPARAMS) if args.algo == 'sac' else dict(PPO_HPARAMS)

    if args.learning_starts is not None:
        hparams['learning_starts'] = args.learning_starts
    if args.buffer_size is not None:
        hparams['buffer_size'] = args.buffer_size

    if args.resume:
        print(f'Resuming from {args.resume}')
        model = AlgoCls.load(args.resume, env=train_env)
    else:
        model = AlgoCls('MlpPolicy', train_env,
                        seed=args.seed, **hparams)

    cfg = {**hparams, 'goal': args.goal, 'seed': args.seed,
           'total_timesteps': args.timesteps, 'obs_dim': 391}
    cfg['policy_kwargs'] = str(cfg['policy_kwargs'])
    cfg_path = CFG_DIR / f'{args.algo}_hparams.yaml'
    with open(cfg_path, 'w') as f:
        yaml.dump(cfg, f)
    print(f'Config saved → {cfg_path}\n')

    # plot saved here — open this file in any image viewer during training
    plot_path = PLOT_DIR / 'training_progress.png'
    print(f'Live plot   → {plot_path}  (updates every 5 episodes)\n')

    callbacks = CallbackList([
        EpisodeLogCallback(plot_path=plot_path),
        CheckpointCallback(
            save_freq   = CHECKPOINT_FREQ,
            save_path   = str(CKPT_DIR),
            name_prefix = f'quadrotor_{args.algo}',
            save_replay_buffer = (args.algo == 'sac'),
            verbose     = 1,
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
        print('\nInterrupted — saving...')

    final = str(MODELS_DIR / f'{args.algo}_final')
    model.save(final)
    print(f'\nSaved → {final}.zip')
    print(f'Training time: {(time.time()-t0)/3600:.2f} h')

    train_env.close()


if __name__ == '__main__':
    main()
