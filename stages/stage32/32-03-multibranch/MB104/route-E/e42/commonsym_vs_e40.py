"""E42 test: does the E40 class of a pair (isolated at B / survives along a symmetric base locus Z_pi / generic) match
whether the pair has a common (anti)symmetry (E32 s1_structure: H = # nontrivial Mobius maps preserving O1 and O2,
A = # anti-Mobius ones)?  This decides whether the Z_pi route sees anything beyond X16.
usage: python3 -I commonsym_vs_e40.py near.pkl all_n.pkl jac.pkl"""
import sys, pickle, collections
import numpy as np
NEAR, ALL, JAC = sys.argv[1:4]
sys.argv = [sys.argv[0], NEAR, ALL]
exec(open(__file__.replace('e42/commonsym_vs_e40.py', 'e32/s1_structure.py')).read().split('stat = collections.Counter()')[0])
rows = [r for r in pickle.load(open(JAC, 'rb')) if 'err' not in r]
tab = collections.defaultdict(collections.Counter)
for r in rows:
    fi, qi, M, om, j, h, ii, jj = bir[r['e']]
    p1, q1, an1, _ = D['reps'][fi]; p2, q2, an2, _ = D['all'][qi]
    m = r['j'] + r['h']; (f1, S1), (f2, S2) = r['fam']; f = min(f1, f2)
    rank = int((r['sv'] > 1e-8 * max(1, r['sv'].max() if r['sv'].size else 1)).sum())
    cls = 'survives' if f >= 4 else ('isolated' if rank == min(m - f, 3) else 'Z_pi-family')
    kind = 'same' if r['same_cover'] else 'diff'
    spread = 'spread' if r['mind'] >= 1e-2 else 'clustered'
    if any(z is None for y in range(6) for k in (0, 1) for z in an1[y][k]):
        tab[(spread, kind, j, cls)]['skip'] += 1; continue
    O1, L1 = pts(an1); O2, L2 = pts(an2, np.linalg.inv(M))
    if np.max(np.abs(O2)) > 1e12:
        tab[(spread, kind, j, cls)]['skip'] += 1; continue
    common = syms([O1, O2], O1)
    H = sum(1 for c, _ in common if not c); A = sum(1 for c, _ in common if c)
    s1 = syms([O1], O1); s2 = syms([O2], O2)
    single = 'both-sym' if s1 and s2 else ('one-sym' if (s1 or s2) else 'no-sym')
    tab[(spread, kind, j, cls)][('H>0' if H else 'H=0') + ('/A>0' if A else '/A=0') + '/' + single] += 1
for k in sorted(tab, key=str):
    print(k, dict(sorted(tab[k].items())))
