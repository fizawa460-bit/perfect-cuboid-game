"""Audit 2026-12-05: orbit-2 covers (stored orbit 2) -- for each, find a partner K' in the same ramification type such that
K+K' and K*K' are Gaussian rationals (PSLQ on [x,1], real and imaginary parts separately).  usage: python3 -I e41_orbit2_pairs.py DATA_DIR"""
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
        rel = mp.pslq([part, 1], maxcoeff=10 ** 150, maxsteps=10 ** 5)
        if not rel or rel[0] == 0 or abs(part + mp.mpf(rel[1]) / rel[0]) > mp.mpf(10) ** -250: return False
    return True
bytype = collections.defaultdict(list)
for i, (t, re, im, r) in K.items():
    if orb.get(i) == 2: bytype[t].append((i, mp.mpc(mp.mpf(re), mp.mpf(im))))
ok = tot = 0; unpaired = []
for t, L in bytype.items():
    for a, (i, z) in enumerate(L):
        tot += 1
        partners = [j for j, w in L if j != i and isGR(z + w) and isGR(z * w)]
        if len(partners) == 1: ok += 1
        else: unpaired.append((i, t, partners))
print('orbit-2 covers', tot, 'with exactly one Gaussian-rational partner', ok, 'other', len(unpaired))
print(unpaired[:5])
