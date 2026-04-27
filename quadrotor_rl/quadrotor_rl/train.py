"""
train.py  —  SAC training (v6: production training mode)
==========================================================

CHANGES FROM v5
────────────────
  A  PCA disabled by default  (use --use-pca to opt in)
     500 random-crash samples were insufficient to represent in-flight
     obs space and the PCA transform was discarding critical state
     information.  Raw 391-D observations with a larger network are
     more reliable.  PCA_FIT_SAMPLES raised to 5000 if PCA IS used.

  B  Network: [256, 256] → [512, 512]
     The 391-D raw observation (360 lidar + 31 state) needs more
     representational capacity.  [512, 512] has ~4× more parameters
     and handles the lidar subspace without compression losses.

  C  gradient_steps: 1 → 4
     Four gradient updates per environment step makes much better use
     of each collected transition.  This is the most impactful change
     for sample efficiency in off-policy algorithms.

  D  learning_starts: 1 000 → 5 000
     More initial exploration before learning begins.  With
     gradient_steps=4 and batch_size=512, starting too early causes
     overfitting to a tiny initial buffer that is mostly crash data.

  E  batch_size: 256 → 512
     Larger batches reduce variance of gradient estimates and work
     well with the bigger network.

  F  use_sde = True,  sde_sample_freq = 64  (SAC only)
     State-Dependent Exploration replaces fixed Gaussian noise with a
     learned, state-conditioned exploration distribution.  Critically,
     it maintains a consistent exploration direction for ~64 steps
     instead of resampling every step — this directly breaks the
     back-and-forth oscillation that was observed with isotropic noise.

  G  DEFAULT_TIMESTEPS: 100 000 → 300 000
     Production run length.  With gradient_steps=4 this is equivalent
     to 1.2M updates — enough for a clean convergence on a 5 m path.

Usage
  python train.py --algo sac --goal 5.0 0.0 2.0
  python train.py --algo sac --timesteps 300000
  python train.py --algo sac --use-pca           # opt-in to PCA
  python train.py --resume path/to/model.zip
"""

import os
import sys
import time
import argparse
import pickle
import yaml
from pathlib import Path
from collections import deque

import numpy as np
import rclpy

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

import gymnasium as gym
from gymnasium import spaces

from stable_baselines3 import SAC, PPO
from stable_baselines3.common.callbacks import (
    CheckpointCallback, CallbackList, BaseCallback)
from stable_baselines3.common.monitor import Monitor

from quadrotor_rl.env import QuadrotorEnv, OBS_DIM, ACT_DIM

ROOT       = Path(__file__).resolve().parents[3]
MODELS_DIR = ROOT / 'rl_models'
CKPT_DIR   = MODELS_DIR / 'checkpoints'
TB_DIR     = MODELS_DIR / 'tb_logs'
CFG_DIR    = MODELS_DIR / 'configs'
PLOT_DIR   = MODELS_DIR / 'plots'
PCA_DIR    = MODELS_DIR / 'pca'

for d in [CKPT_DIR, TB_DIR, CFG_DIR, PLOT_DIR, PCA_DIR]:
    d.mkdir(parents=True, exist_ok=True)

# ─────────────────────────────────────────────────────────────
# Training defaults
# ─────────────────────────────────────────────────────────────
PCA_COMPONENTS      = 64
DEFAULT_TIMESTEPS   = 300_000   # v6: 100k→300k (production run length)
DEFAULT_LEARN_START = 5_000     # v6: 1k→5k  (diverse buffer before training)
DEFAULT_BUFFER      = 100_000
CHECKPOINT_FREQ     = 10_000
PCA_FIT_SAMPLES     = 5_000     # v6: 500→5000 (only used with --use-pca)


# ─────────────────────────────────────────────────────────────
# PCA wrapper
# ─────────────────────────────────────────────────────────────

class PCAObsWrapper(gym.ObservationWrapper):

    def __init__(self, env, n_components=64, disable=False):
        super().__init__(env)
        self.disable = disable
        self.n_components = n_components
        self.scaler = StandardScaler()
        self.pca    = PCA(n_components=n_components)
        self._fitted = False

        if disable:
            self.observation_space = env.observation_space
        else:
            self.observation_space = spaces.Box(
                low=-10.0, high=10.0,
                shape=(n_components,), dtype=np.float32)

    def observation(self, obs):
        if self.disable or not self._fitted:
            return obs.astype(np.float32)
        obs = np.asarray(obs, dtype=np.float32).reshape(1, -1)
        scaled = self.scaler.transform(obs)
        reduced = self.pca.transform(scaled)
        return np.clip(reduced[0], -10.0, 10.0).astype(np.float32)

    def fit(self, samples):
        if self.disable: return
        print(f'\n  Fitting scaler on {samples.shape[0]} samples...')
        self.scaler.fit(samples)
        print(f'  Fitting PCA ({self.n_components} components)...')
        self.pca.fit(self.scaler.transform(samples))
        explained = float(self.pca.explained_variance_ratio_.sum())
        print(f'  PCA kept {explained*100:.1f}% of the signal '
              f'({OBS_DIM}D → {self.n_components}D)')
        self._fitted = True

    def save(self, path):
        with open(path, 'wb') as f:
            pickle.dump({'scaler': self.scaler, 'pca': self.pca,
                         'n_components': self.n_components,
                         'fitted': self._fitted}, f)


def collect_pca_samples(env, n_samples):
    samples = np.zeros((n_samples, OBS_DIM), dtype=np.float32)
    print(f'\n  Collecting {n_samples} samples with random actions...')
    print(f'  (Drone will fly around randomly — this is normal)')

    obs, _ = env.reset()
    i = 0
    while i < n_samples:
        action = env.action_space.sample()
        obs, _, done, truncated, _ = env.step(action)
        if obs.shape[0] == OBS_DIM:
            samples[i] = obs
        else:
            raw_obs, _, _ = env.unwrapped._obs_and_nearest()
            samples[i] = raw_obs
        i += 1
        if i % 500 == 0:
            print(f'    {i}/{n_samples}')
        if done or truncated:
            obs, _ = env.reset()
    print(f'  Sample collection done.\n')
    return samples


# ─────────────────────────────────────────────────────────────
# Hyperparameters
# ─────────────────────────────────────────────────────────────

SAC_HPARAMS = dict(
    learning_rate          = 3e-4,
    buffer_size            = DEFAULT_BUFFER,
    learning_starts        = DEFAULT_LEARN_START,  # v6: 5000
    batch_size             = 512,                  # v6: 256→512
    tau                    = 0.005,
    gamma                  = 0.99,
    train_freq             = 1,
    gradient_steps         = 4,                    # v6: 1→4 (4× more updates/step)
    ent_coef               = 'auto',
    target_update_interval = 1,
    target_entropy         = 'auto',
    # v6: State-Dependent Exploration.
    #   - Learns a state-conditioned noise distribution instead of fixed Gaussian.
    #   - Resamples noise every 64 steps → coherent exploration direction for
    #     ~5 s of flight, eliminating the back-and-forth oscillation seen with
    #     step-wise isotropic noise.
    use_sde                = True,
    sde_sample_freq        = 64,
    policy_kwargs          = dict(
        net_arch           = [512, 512],           # v6: [256,256]→[512,512]
        log_std_init       = -3,                   # start with small exploration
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


# ─────────────────────────────────────────────────────────────
# Episode logger — plain English
# ─────────────────────────────────────────────────────────────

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
                dist   = self.dists[-1]
                minobs = self.min_obs[-1]

                print(f'  ep {ep_num:3d}  '
                      f'reward={r:+7.1f}  (avg20={mean20:+7.1f})  '
                      f'steps={l:4d}  {outcome}  '
                      f'final_dist={dist:4.2f}m  '
                      f'nearest_obstacle={minobs:4.2f}m')
        return True


# ─────────────────────────────────────────────────────────────
# Summary plot
# ─────────────────────────────────────────────────────────────

def save_summary_plot(logger, path: Path):
    if len(logger.episodes) < 2:
        print('  Too few episodes to plot')
        return

    fig = plt.figure(figsize=(12, 10), facecolor='#0f0f1a')
    gs  = gridspec.GridSpec(4, 1, hspace=0.5,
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
        ax_r.axvline(ep, color='#06d6a0', alpha=0.4, linewidth=0.7,
                     linestyle='--')
    for ep in logger.crash_eps:
        ax_r.axvline(ep, color='#ef476f', alpha=0.15, linewidth=0.5,
                     linestyle=':')
    for ep in logger.invert_eps:
        ax_r.axvline(ep, color='#f4a261', alpha=0.2, linewidth=0.5,
                     linestyle=':')
    ax_r.set_ylabel('Reward', color='#caf0f8')
    ax_r.set_title('Reward per episode  (green=goal, red=crash, orange=flipped)',
                    color='#caf0f8', fontsize=11)
    ax_r.legend(loc='upper left', fontsize=8,
                facecolor='#1a1a2e', labelcolor='#caf0f8')

    ax_d.plot(logger.episodes, logger.dists,
              color='#a8dadc', alpha=0.4, linewidth=0.8, label='final dist')
    ax_d.plot(logger.episodes, rolling(logger.dists),
              color='#f4a261', linewidth=2.2, label='avg20')
    ax_d.axhline(1.0, color='#06d6a0', linewidth=1.0,
                 linestyle='--', label='goal reached')
    ax_d.set_ylabel('Dist to goal (m)', color='#caf0f8')
    ax_d.set_title('How close to goal at end', color='#caf0f8', fontsize=11)
    ax_d.legend(loc='upper right', fontsize=8,
                facecolor='#1a1a2e', labelcolor='#caf0f8')

    ax_l.plot(logger.episodes, logger.lengths,
              color='#c77dff', alpha=0.4, linewidth=0.8, label='steps')
    ax_l.plot(logger.episodes, rolling(logger.lengths),
              color='#e0aaff', linewidth=2.2, label='avg20')
    ax_l.set_ylabel('Steps', color='#caf0f8')
    ax_l.set_title('How long each episode lasted', color='#caf0f8', fontsize=11)
    ax_l.legend(loc='upper left', fontsize=8,
                facecolor='#1a1a2e', labelcolor='#caf0f8')

    ax_o.plot(logger.episodes, logger.min_obs,
              color='#ffadad', alpha=0.4, linewidth=0.8, label='nearest')
    ax_o.plot(logger.episodes, rolling(logger.min_obs),
              color='#ff6b6b', linewidth=2.2, label='avg20')
    ax_o.axhline(0.45, color='#ef476f', linewidth=1.0,
                 linestyle='--', label='crash distance')
    ax_o.set_ylabel('Obstacle dist (m)', color='#caf0f8')
    ax_o.set_xlabel('Episode', color='#caf0f8')
    ax_o.set_title('Closest obstacle when episode ended',
                    color='#caf0f8', fontsize=11)
    ax_o.legend(loc='upper left', fontsize=8,
                facecolor='#1a1a2e', labelcolor='#caf0f8')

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
    ni = len(logger.invert_eps)
    fig.suptitle(
        f'Quadrotor RL   │   {n} episodes   │   '
        f'goals {ng} ({100*ng/n:.0f}%)   │   '
        f'crashes {nc} ({100*nc/n:.0f}%)   │   '
        f'flipped {ni} ({100*ni/n:.0f}%)',
        color='#caf0f8', fontsize=13, fontweight='bold'
    )

    plt.savefig(path, dpi=120, bbox_inches='tight', facecolor='#0f0f1a')
    plt.close(fig)
    print(f'  Plot saved to  {path}')


# ─────────────────────────────────────────────────────────────
# CLI
# ─────────────────────────────────────────────────────────────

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
    # v6: PCA is OFF by default.  Use --use-pca to opt in.
    # Raw 391-D obs with a [512,512] network is more reliable.
    p.add_argument('--use-pca',         action='store_true',
                   help='Enable PCA obs compression (needs 5000 samples, slow)')
    p.add_argument('--pca-samples',     type=int, default=PCA_FIT_SAMPLES)
    return p.parse_args()


def main():
    args = parse_args()
    if not rclpy.ok():
        rclpy.init()

    pca_enabled = args.use_pca

    print()
    print('=' * 66)
    print(f'  Quadrotor RL training — v6 production mode')
    print(f'  Algorithm    : {args.algo.upper()}')
    print(f'  Goal         : {tuple(args.goal)}')
    print(f'  Total steps  : {args.timesteps:,}  (~{args.timesteps//100} episodes)')
    print(f'  PCA          : '
          f'{"ENABLED (" + str(PCA_COMPONENTS) + "D, " + str(args.pca_samples) + " samples)" if pca_enabled else "OFF — raw 391-D observations"}')
    print(f'  Network      : [512, 512]  (both actor and critic)')
    print(f'  SDE          : {"ON" if args.algo == "sac" else "N/A (PPO)"}')
    print(f'  gradient_steps: {SAC_HPARAMS["gradient_steps"] if args.algo == "sac" else "N/A"}')
    print(f'  Models go to : {MODELS_DIR}')
    print('=' * 66)

    raw_env = QuadrotorEnv(goal=tuple(args.goal),
                            random_goal=args.random_goal)

    if pca_enabled:
        wrapped_env = PCAObsWrapper(raw_env, n_components=PCA_COMPONENTS)
        wrapped_env.disable = True
        samples = collect_pca_samples(wrapped_env, args.pca_samples)
        wrapped_env.disable = False
        wrapped_env.fit(samples)
        wrapped_env.save(PCA_DIR / f'{args.algo}_pca.pkl')
    else:
        wrapped_env = raw_env

    env = Monitor(wrapped_env, str(MODELS_DIR / 'monitor_logs'))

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
           'pca_enabled': pca_enabled,
           'pca_components': PCA_COMPONENTS if pca_enabled else None}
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
        avg_r   = float(np.mean(episode_logger.rewards))
        last_20 = float(np.mean(episode_logger.rewards[-20:]))
        print()
        print('-' * 66)
        print(f'  SUMMARY')
        print(f'    Episodes run     : {n}')
        print(f'    Reached goal     : {ng} ({100*ng/n:.1f}%)')
        print(f'    Crashed          : {nc} ({100*nc/n:.1f}%)')
        print(f'    Flipped over     : {ni} ({100*ni/n:.1f}%)')
        print(f'    Average reward   : {avg_r:+.1f}')
        print(f'    Last 20 episodes : {last_20:+.1f}')
        print('-' * 66)

    env.close()


if __name__ == '__main__':
    main()
