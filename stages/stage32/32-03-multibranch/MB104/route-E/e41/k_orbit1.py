"""E41 test T3: for degree-4 covers of Galois orbit 1 (field of moduli Q(i)), read K as a Gaussian rational and factor
numerator and denominator norms; mark covers that occur in E40 near-candidate pairs.
usage: python3 -I k_orbit1.py orb4_full.pkl K4_all_s*.pkl -- jac44.pkl K4_reps.pkl"""
import sys, pickle, collections
import mpmath as mp, sympy as sp
mp.mp.dps = 420
args = sys.argv[1:]; k = args.index('--')
orb = pickle.load(open(args[0], 'rb')); KA = {}
for f in args[1:k]: KA.update(pickle.load(open(f, 'rb')))
rows = [r for r in pickle.load(open(args[k + 1], 'rb')) if 'err' not in r]
KR = pickle.load(open(args[k + 2], 'rb'))
inpair = set(r['qi'] for r in rows)
# reps -> table covers by K
for i, (t, re, im, res) in KR.items():
    z = mp.mpc(re, im)
    for a, (t2, r2, i2, _) in KA.items():
        if t2 == t and abs(mp.mpc(r2, i2) - z) < mp.mpf(10) ** -150 * (1 + abs(z)):
            if any(r['fi'] == i for r in rows): inpair.add(a)
def gauss(x):
    out = []
    for part in (mp.re(x), mp.im(x)):
        rel = mp.pslq([part, 1], maxcoeff=10 ** 60, maxsteps=10 ** 6)
        if rel is None: return None
        out.append(sp.Rational(-rel[1], rel[0]))
    return out[0] + sp.I * out[1]
for i in sorted(orb):
    if orb[i] != 1: continue
    t, re, im, res = KA[i]
    g = gauss(mp.mpc(re, im))
    if g is None: print(i, t, 'not read'); continue
    den = sp.lcm(sp.fraction(sp.re(g))[1], sp.fraction(sp.im(g))[1])
    num = sp.expand(g * den)
    N = sp.re(num) ** 2 + sp.im(num) ** 2
    print(i, t, 'in pairs' if i in inpair else 'not in pairs', 'den', sp.factorint(den), 'norm(num)', sp.factorint(N) if N != 0 else 0)
