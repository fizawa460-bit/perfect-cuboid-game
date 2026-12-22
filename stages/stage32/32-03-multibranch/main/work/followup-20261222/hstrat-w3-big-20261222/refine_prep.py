#!/usr/bin/env python3
"""Prepare gp refinement input from numeric legs.

Unknowns per leg: a2,a1,a0,b2,b1,b0, then for prof3 groups (al,m2,m1,m0),
prof2 groups (p,q,r2,r1,r0), prof1 groups (w).  Equations: factor
identities / critical equations in canonical form f=x*N^2/D^2.
Initial aux values from numeric roots of P_zeta.
Output: legs_init.txt (one leg per line, re im pairs), and refine.gp
template is separate (refine.gp) reading that file.
"""
import sys
import numpy as np
from gen_system2 import groups

def poly_coeffs(a, b, zeta):
    # x*N^2 - zeta*D^2, low->high
    N = np.array([a[2], a[1], a[0], 1], complex)
    D = np.array([b[2], b[1], b[0], 1], complex)
    P = np.zeros(8, complex)
    P[1:] += np.convolve(N, N)
    P[:7] -= complex(zeta) * np.convolve(D, D)
    return P

def aux_init(a, b, zeta, prof):
    P = poly_coeffs(a, b, zeta)
    roots = np.roots(P[::-1])
    # cluster roots: double roots appear twice
    # pair closest roots first (prof pairs), rest singles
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
        assert len(doubles) == 3 and len(singles) == 1, (doubles, singles)
        m2 = -sum(doubles)
        m1 = doubles[0]*doubles[1] + doubles[0]*doubles[2] + doubles[1]*doubles[2]
        m0 = -doubles[0]*doubles[1]*doubles[2]
        return [singles[0], m2, m1, m0]
    if prof == 2:
        assert len(doubles) == 2 and len(singles) == 3, (doubles, singles)
        p_ = -(doubles[0]+doubles[1]); q_ = doubles[0]*doubles[1]
        r2 = -sum(singles)
        r1 = singles[0]*singles[1] + singles[0]*singles[2] + singles[1]*singles[2]
        r0 = -singles[0]*singles[1]*singles[2]
        return [p_, q_, r2, r1, r0]
    if prof == 1:
        assert len(doubles) == 1, (doubles, singles)
        return [doubles[0]]
    return []

if __name__ == '__main__':
    type_digits = sys.argv[1]
    legs = np.load(f'covers{type_digits}_legs.npy',allow_pickle=True).astype(complex)
    lines = []
    for leg in legs:
        a2, a1, a0, b2, b1, b0 = leg
        a = [a2, a1, a0]; b = [b2, b1, b0]
        vals = list(leg)
        for zeta, prof in groups(type_digits):
            if prof:
                vals += aux_init(a, b, zeta, prof)
        lines.append(' '.join(f'{z.real:.17g} {z.imag:.17g}' for z in vals))
    open(f'legs_init_{type_digits}.txt', 'w').write('\n'.join(lines) + '\n')
    print(f'{type_digits}: {len(lines)} legs, {len(lines[0].split())//2} unknowns each')
