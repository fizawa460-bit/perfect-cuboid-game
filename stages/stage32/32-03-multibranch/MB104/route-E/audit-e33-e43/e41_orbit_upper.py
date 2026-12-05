"""Audit 2026-12-05: upper bound of Galois orbit sizes (degree 4).  Per ramification type, the covers whose stored orbit is k
and which number exactly k form one claimed orbit; check that the elementary symmetric polynomials e_1..e_k of their K
values are Gaussian rationals (PSLQ [x,1] on Re and Im).  This shows K has Q(i)-degree <= k (orbit <= k).  Irreducibility
(orbit >= k) is NOT checked here.  usage: python3 -I e41_orbit_upper.py DATA_DIR"""
import sys, pickle, glob, collections
import mpmath as mp
mp.mp.dps = 420
D = sys.argv[1]
K = {}
for f in sorted(glob.glob(D + '/K4_all_s*.pkl')): K.update(pickle.load(open(f, 'rb')))
orb = pickle.load(open(D + '/orb4_full.pkl', 'rb'))
def isGR(x):
    for part in (x.real, x.imag):
        if abs(part) < mp.mpf(10) ** -300: continue
        rel = mp.pslq([part, 1], maxcoeff=10 ** 190, maxsteps=10 ** 5)
        if not rel or rel[0] == 0 or abs(part + mp.mpf(rel[1]) / rel[0]) > mp.mpf(10) ** -200: return False
    return True
g = collections.defaultdict(list)
for i, (t, re, im, r) in K.items():
    if re is not None: g[(t, orb[i])].append(mp.mpc(mp.mpf(re), mp.mpf(im)))
res = collections.Counter(); bad = []
for (t, k), L in g.items():
    if k in (1, 2): continue
    if len(L) != k:
        res[(k, 'class size != k (%d)' % len(L))] += 1; continue
    c = [mp.mpc(1)]
    for v in L: c = [a - v * b for a, b in zip(c + [0], [0] + c)]
    ok = all(isGR(a) for a in c[1:])
    res[(k, 'all e_m in Q(i)' if ok else 'NOT recognised')] += 1
    if not ok: bad.append((t, k))
print(dict(sorted(res.items(), key=str))); print('not recognised:', bad[:10])
