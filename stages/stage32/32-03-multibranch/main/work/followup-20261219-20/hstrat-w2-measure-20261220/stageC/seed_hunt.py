#!/usr/bin/env python3
"""Hunt for a seed cover whose theta is not in the existing set."""
import sys
import numpy as np
from mono_own import System, seed_one, to_system, theta_of

prof = [1, 1, 1, 3, 3, 3]
ys = [y for y in range(6) for _ in range(prof[y])]
existing = np.load('mono_legs_111333.npy')[:, 1]
start = int(sys.argv[1]); count = int(sys.argv[2])
for seed in range(start, start + count):
    rng = np.random.default_rng(seed)
    fixed = np.array([0.31+0.17j, -0.52+0.44j, 0.13-0.61j])
    L = rng.normal(size=16) + 1j*rng.normal(size=16)
    S = System(ys, fixed, L)
    raw = seed_one(prof, fixed, L, rng, starts=30)
    if raw is None:
        print(seed, 'seed failed', flush=True)
        continue
    u0, assign, cc = raw
    u = to_system(u0, assign, cc, S)
    if u is None:
        print(seed, 'convert failed', flush=True)
        continue
    th = theta_of(S, u)
    if th is None:
        print(seed, 'theta none', flush=True)
        continue
    d = np.abs(existing - th[1]).min()
    print(seed, 'theta', th[1], 'dist to existing', d, flush=True)
    if d > 1e-6:
        np.save(f'seed_hunt_sol_{seed}.npy', u)
        np.save(f'seed_hunt_L_{seed}.npy', L)
        print('FOUND new component seed', seed, flush=True)
