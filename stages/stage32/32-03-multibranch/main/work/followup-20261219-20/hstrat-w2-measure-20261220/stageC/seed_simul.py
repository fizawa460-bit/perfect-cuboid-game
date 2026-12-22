#!/usr/bin/env python3
"""Simultaneous seed: move all critical values to B at once (own version)."""
import sys
import numpy as np
from mono_own import System, track, homB, frame, mobius_poly, to_system, theta_of

prof = [1, 1, 1, 3, 3, 3]
ys = [y for y in range(6) for _ in range(prof[y])]
existing = np.load('mono_legs_111333.npy')[:, 1]
seed = int(sys.argv[1]); N = int(sys.argv[2])
rng = np.random.default_rng(seed)
fixed = np.array([0.31+0.17j, -0.52+0.44j, 0.13-0.61j])
L = rng.normal(size=16) + 1j*rng.normal(size=16)
Sg = System(list(range(12)), fixed, L)
U, Wst = [], []
while len(U) < N:
    p = rng.normal(size=8) + 1j*rng.normal(size=8)
    q = rng.normal(size=8) + 1j*rng.normal(size=8)
    W = np.polysub(np.polymul(np.polyder(p[::-1]), q[::-1]),
                   np.polymul(p[::-1], np.polyder(q[::-1])))
    W = np.trim_zeros(W, 'f')
    if len(W) != 13:
        continue
    cr = np.roots(W)
    if len(cr) != 12:
        continue
    sep = np.abs(cr[:, None]-cr[None, :]) + np.eye(12)
    if sep.min() < 1e-3:
        continue
    rng.shuffle(cr)
    T = frame(cr[:3]) @ np.linalg.inv(frame(fixed))
    P2, Q2 = mobius_poly(p, T), mobius_poly(q, T)
    x = np.concatenate([P2, Q2]); x = x/(x @ L)
    Ti = np.linalg.inv(T)
    cn = (Ti[0, 0]*cr + Ti[0, 1])/(Ti[1, 0]*cr + Ti[1, 1])
    vals = np.stack([np.polyval(P2[::-1], cn), np.polyval(Q2[::-1], cn)], -1)
    U.append(np.concatenate([x, cn[3:]]))
    Wst.append(vals/np.linalg.norm(vals, axis=1)[:, None])
U = np.array(U); Wst = np.array(Wst)
Wt = homB()[ys]
g = np.exp(2j*np.pi*rng.random((N, 12)))[:, :, None]
Uend, ok, steps = track(Sg, U, Wst*g, np.broadcast_to(Wt, (N, 12, 2)), h0=0.02, hmin=1e-9)
print(f'paths {N} reached {ok.sum()} steps {steps}', flush=True)
S = System(ys, fixed, L)
found = 0
for u in Uend[ok]:
    _, _, cc = Sg.unpack(u[None]); cc = cc[0]
    if min(abs(cc[i]-cc[j]) for i in range(12) for j in range(i)) < 1e-4:
        continue
    uu = to_system(u, np.array(ys), cc, S)
    if uu is None:
        continue
    th = theta_of(S, uu)
    if th is None:
        continue
    d = np.abs(existing - th[1]).min()
    print('valid theta', th[1], 'dist', d, flush=True)
    if d > 1e-6:
        np.save(f'seed_simul_sol_{seed}_{found}.npy', uu)
        np.save(f'seed_simul_L_{seed}.npy', L)
        print('FOUND', seed, found, flush=True)
        found += 1
print('done found', found)
