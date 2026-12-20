#!/usr/bin/env python3
"""Aut(B) closure images of found covers (own implementation)."""
import sys, itertools
import numpy as np
from mono_own import System, to_system, theta_of, frame
from numeric_covers import BP

Bvals = [0, np.inf, 1, -1, 1j, -1j]

def mobius_from_pairs(src, dst):
    # T maps src[i] -> dst[i], via frame matrices (finite points only here)
    return frame(np.array(dst, complex)) @ np.linalg.inv(frame(np.array(src, complex)))

def apply_mob(T, z):
    if np.isinf(z):
        return T[0, 0]/T[1, 0] if abs(T[1, 0]) > 1e-12 else np.inf
    den = T[1, 0]*z + T[1, 1]
    return np.inf if abs(den) < 1e-12 else (T[0, 0]*z + T[0, 1])/den

def autB_stabilizer(prof):
    finite = [0, 2, 3, 4, 5]  # indices of finite B points
    out = []
    seen = set()
    for src in itertools.combinations(finite, 3):
        for dst in itertools.permutations(finite, 3):
            T = mobius_from_pairs([Bvals[i] for i in src], [Bvals[i] for i in dst])
            perm = []
            ok = True
            for z in Bvals:
                w = apply_mob(T, z)
                j = min(range(6), key=lambda j: abs(w - Bvals[j]) if not (np.isinf(w) or np.isinf(Bvals[j]))
                        else (0 if np.isinf(w) and np.isinf(Bvals[j]) else 9))
                if not (np.isinf(w) and np.isinf(Bvals[j])) and abs(w - Bvals[j]) > 1e-8:
                    ok = False; break
                perm.append(j)
            if not ok or sorted(perm) != list(range(6)):
                continue
            if tuple(perm) in seen:
                continue
            seen.add(tuple(perm))
            if all(prof[perm[y]] == prof[y] for y in range(6)):
                out.append((T, perm))
    return out

if __name__ == '__main__':
    type_digits = sys.argv[1]
    theta_idx = int(sys.argv[2])
    prof = [int(c) for c in type_digits]
    ys = [y for y in range(6) for _ in range(prof[y])]
    rng = np.random.default_rng(1)
    fixed = np.array([0.31+0.17j, -0.52+0.44j, 0.13-0.61j])
    L = rng.normal(size=16) + 1j*rng.normal(size=16)
    S = System(ys, fixed, L)
    sols = list(np.load(f'mono_sols_{type_digits}.npy'))
    thetas = []
    legs = []
    for u in sols:
        th = theta_of(S, u)
        thetas.append(th[theta_idx]); legs.append(th)
    print(f'start {len(sols)} covers')
    stab = autB_stabilizer(prof)
    print(f'Aut(B) stabilizer size {len(stab)} perms {[p for _, p in stab]}')
    base = list(sols)
    for T, perm in stab:
        new = 0
        for u in base:
            p, q, cc = S.unpack(u[None])
            p, q, cc = p[0], q[0], cc[0]
            P2 = T[0, 0]*p + T[0, 1]*q
            Q2 = T[1, 0]*p + T[1, 1]*q
            u2 = np.concatenate([P2, Q2, cc[3:]])
            assign = np.array([perm[y] for y in ys])
            uu = to_system(u2, assign, cc, S)
            if uu is None:
                continue
            th = theta_of(S, uu)
            if th is None:
                continue
            if all(abs(th[theta_idx]-t) > 1e-8 for t in thetas):
                thetas.append(th[theta_idx]); sols.append(uu); legs.append(th); new += 1
        print(f'perm {perm}: new {new}, total {len(sols)}')
    np.save(f'mono_sols_{type_digits}.npy', np.array(sols))
    np.save(f'mono_legs_{type_digits}.npy', np.array(legs))
    print(f'done {len(sols)} covers')
