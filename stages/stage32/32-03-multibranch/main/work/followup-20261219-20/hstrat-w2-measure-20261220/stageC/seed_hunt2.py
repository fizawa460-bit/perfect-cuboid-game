#!/usr/bin/env python3
"""Seed covers of Aut(B)-orbit types, closure-map to 111333, check theta."""
import sys, itertools
import numpy as np
from mono_own import System, seed_one, to_system, theta_of
from closure_own import autB_stabilizer, mobius_from_pairs, apply_mob, Bvals

target_prof = [1, 1, 1, 3, 3, 3]
existing = np.load('mono_legs_111333.npy')[:, 1]

def all_autB():
    # stabilizer of zero prof gives all Aut(B)
    return autB_stabilizer([0]*6)

AUT = all_autB()
print('Aut(B) size', len(AUT), flush=True)

def closure_to_target(u, S_old, prof_old):
    ys_old = S_old.ys
    out = []
    for T, perm in AUT:
        if any(target_prof[perm[y]] != prof_old[y] for y in range(6)):
            continue
        p, q, cc = S_old.unpack(u[None])
        p, q, cc = p[0], q[0], cc[0]
        P2 = T[0, 0]*p + T[0, 1]*q
        Q2 = T[1, 0]*p + T[1, 1]*q
        u2 = np.concatenate([P2, Q2, cc[3:]])
        assign = np.array([perm[y] for y in ys_old])
        out.append((u2, assign, cc, perm))
    return out

types = []
for prof3 in itertools.combinations(range(6), 3):
    prof = [3 if y in prof3 else 1 for y in range(6)]
    if prof != target_prof:
        types.append(prof)
seed0 = int(sys.argv[1])
for ti, prof in enumerate(types):
    ys = [y for y in range(6) for _ in range(prof[y])]
    for trial in range(3):
        seed = seed0 + ti*10 + trial
        rng = np.random.default_rng(seed)
        fixed = np.array([0.31+0.17j, -0.52+0.44j, 0.13-0.61j])
        L = rng.normal(size=16) + 1j*rng.normal(size=16)
        S = System(ys, fixed, L)
        raw = seed_one(prof, fixed, L, rng, starts=30)
        if raw is None:
            print(prof, trial, 'seed failed', flush=True)
            continue
        u0, assign, cc = raw
        u = to_system(u0, assign, cc, S)
        if u is None:
            print(prof, trial, 'convert failed', flush=True)
            continue
        # target system with same L
        ys_t = [y for y in range(6) for _ in range(target_prof[y])]
        St = System(ys_t, fixed, L)
        for u2, assign2, cc2, perm in closure_to_target(u, S, prof):
            uu = to_system(u2, assign2, cc2, St)
            if uu is None:
                continue
            th = theta_of(St, uu)
            if th is None:
                continue
            d = np.abs(existing - th[1]).min()
            print(prof, trial, 'perm', perm, 'theta', th[1], 'dist', d, flush=True)
            if d > 1e-6:
                np.save(f'seed_hunt2_sol_{seed}.npy', uu)
                np.save(f'seed_hunt2_L_{seed}.npy', L)
                print('FOUND', prof, seed, flush=True)
print('done')
