#!/usr/bin/env python3
"""Standalone (no sympy) refinement shard filler for 111333 on PC."""
import numpy as np

GROUPS = [(1, 1), (-1, 1), (-1j, 1), (1j, 3)]

def poly_coeffs(a, b, zeta):
    N = np.array([a[2], a[1], a[0], 1], complex)
    D = np.array([b[2], b[1], b[0], 1], complex)
    P = np.zeros(8, complex)
    P[1:] += np.convolve(N, N)
    P[:7] -= zeta * np.convolve(D, D)
    return P

def aux_init(a, b, zeta, prof):
    P = poly_coeffs(a, b, zeta)
    roots = np.roots(P[::-1])
    remaining = list(range(7))
    doubles = []
    for _ in range(prof):
        best = min(((abs(roots[i]-roots[j]), i, j)
                    for ii, i in enumerate(remaining) for j in remaining[ii+1:]))
        _, i, j = best
        doubles.append((roots[i]+roots[j])/2)
        remaining.remove(i); remaining.remove(j)
    singles = [roots[i] for i in remaining]
    if prof == 3:
        m2 = -sum(doubles)
        m1 = doubles[0]*doubles[1] + doubles[0]*doubles[2] + doubles[1]*doubles[2]
        m0 = -doubles[0]*doubles[1]*doubles[2]
        return [singles[0], m2, m1, m0]
    return [doubles[0]]

legs = np.load('mono_legs_111333_seed2.npy')
tpl = open('refine_111333_template.gp').read()
NSHARD = 12
for shard in range(NSHARD):
    idxs = list(range(shard, len(legs), NSHARD))
    lines = []
    for k, i in enumerate(idxs):
        leg = legs[i]
        a = [leg[0], leg[1], leg[2]]; b = [leg[3], leg[4], leg[5]]
        vals = list(leg)
        for zeta, prof in GROUPS:
            vals += aux_init(a, b, zeta, prof)
        lines.append(f'init[{k+1}]=[' + ','.join(
            f'({z.real:.17g}+{z.imag:.17g}*I)' for z in vals) + ']~;')
    gp = (tpl.replace('__NLEG__', str(len(idxs)))
             .replace('__INIT__', '\n'.join(lines))
             .replace('__IDXS__', ','.join(str(i) for i in idxs))
             .replace('__SHARD__', str(shard)))
    open(f'refine_111333_{shard}.gp', 'w').write(gp)
print(f'{len(legs)} legs, {NSHARD} shards')
