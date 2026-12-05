"""E42: the degree-6 pairs (diff, j = 6) that survive along a symmetric base locus Z_pi but have no common symmetry:
branch patterns, decomposability (two base points with only double points), and which pi's tangent holds the kernel.
usage: python3 -I z_nocommon.py near.pkl all_n.pkl jac.pkl"""
import sys, pickle, collections, os
import numpy as np
NEAR, ALL, JAC = sys.argv[1:4]
sys.argv = [sys.argv[0], NEAR, ALL]
exec(open(__file__.replace('e42/z_nocommon.py', 'e32/s1_structure.py')).read().split('stat = collections.Counter()')[0])
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'e40'))
from symdirs import SYMS
def inside(K, T):
    if T.shape[1] < K.shape[1]: return False
    Q, _ = np.linalg.qr(T); return np.linalg.norm(K - Q @ (Q.conj().T @ K)) < 1e-5
rows = [r for r in pickle.load(open(JAC, 'rb')) if 'err' not in r]
c = collections.Counter()
for r in rows:
    if r['same_cover'] or r['mind'] < 1e-2 or r['j'] != 6: continue
    m = r['j'] + r['h']; (f1, S1), (f2, S2) = r['fam']; f = min(f1, f2)
    rank = int((r['sv'] > 1e-8 * max(1, r['sv'].max())).sum())
    if f >= 4 or rank == min(m - f, 3): continue
    fi, qi, M, om, j, h, ii, jj = bir[r['e']]
    an1 = D['reps'][fi][2]; an2 = D['all'][qi][2]
    if any(z is None for y in range(6) for k in (0, 1) for z in an1[y][k]): continue
    O1, L1 = pts(an1); O2, L2 = pts(an2, np.linalg.inv(M))
    if syms([O1, O2], O1): continue
    n = len(D['reps'][fi][0]) - 1
    dec = lambda pat: sum(1 for t in pat if 2 * t == n) >= 2
    u, s, vh = np.linalg.svd(r['J']); K = vh[rank:].conj().T
    pis = tuple(sorted(o for pi, o, T in SYMS if inside(K, T)))
    if not (dec(r['pat'][0]) and dec(r['pat'][1])): print('EXC', r['e'], r['pat'], pis, flush=True)
    c[(r['pat'], 'decomp' if dec(r['pat'][0]) and dec(r['pat'][1]) else ('one-decomp' if dec(r['pat'][0]) or dec(r['pat'][1]) else 'indecomp'), pis)] += 1
for k, v in c.most_common(): print(v, k)
