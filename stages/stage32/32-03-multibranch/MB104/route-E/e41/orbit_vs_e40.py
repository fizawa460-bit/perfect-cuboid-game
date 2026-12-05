"""E41 test T1: Galois orbit size (over Q(i)) of both covers of each E40 pair (degree 4), against the E40 class
(isolated / sym / survives).  Orbit of a query-side representative = orbit of the table cover with the same K invariant.
usage: python3 -I orbit_vs_e40.py orb4.pkl K4_all_s*.pkl -- K4_reps.pkl jac44.pkl"""
import sys, pickle, collections
import numpy as np
import mpmath as mp
mp.mp.dps = 420
args = sys.argv[1:]; k = args.index('--')
orb = pickle.load(open(args[0], 'rb'))
KA = {}
for f in args[1:k]: KA.update(pickle.load(open(f, 'rb')))
KR = pickle.load(open(args[k + 1], 'rb')); rows = [r for r in pickle.load(open(args[k + 2], 'rb')) if 'err' not in r]
keyA = {}
for i, (t, re, im, res) in KA.items():
    keyA.setdefault(t, []).append((i, mp.mpc(re, im)))
rep2all = {}
for i, (t, re, im, res) in KR.items():
    z = mp.mpc(re, im)
    c = [a for a, w in keyA.get(t, []) if abs(w - z) < mp.mpf(10) ** -150 * (1 + abs(z))]
    rep2all[i] = c[0] if len(c) == 1 else None
print('reps matched to table covers:', sum(v is not None for v in rep2all.values()), '/', len(rep2all))
def ob(i): return orb.get(i, '?') if i is not None else '?'
tab = collections.defaultdict(collections.Counter)
for r in rows:
    m = r['j'] + r['h']; (f1, S1), (f2, S2) = r['fam']; f = min(f1, f2)
    rank = int((r['sv'] > 1e-8 * max(1, r['sv'].max() if r['sv'].size else 1)).sum())
    cls = 'survives(f>=4)' if f >= 4 else ('isolated' if rank == min(m - f, 3) else 'bigger-subfamily')
    kind = 'same' if r['same_cover'] else 'diff'
    o1 = ob(rep2all.get(r['fi'])); o2 = ob(r['qi'])
    tab[(kind, r['j'], cls)][(o1, o2) if (o1 == '?' or o2 == '?') else tuple(sorted((o1, o2)))] += 1
for key in sorted(tab):
    print(key, dict(sorted(tab[key].items(), key=str)))
allorb = collections.Counter(orb.values())
print('all covers with orbit read:', dict(allorb))
