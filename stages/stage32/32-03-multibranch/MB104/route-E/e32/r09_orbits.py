"""E35 R09: exact Galois orbits (over Q(i)) of slack-0 covers, per branch profile t.
P_t(x) = prod_{covers c with profile t} (x - J(c)) has coefficients in Q(i) (the set is Gal(Qbar/Q(i))-stable).
Read each coefficient as a Gaussian rational (PSLQ on [x, 1]), factor P_t over Q(i) (sympy), and assign each cover to the
factor it is a root of. Factor degree = Galois orbit size of that cover, provided J separates the covers (checked).
usage: python3 -I r09_orbits.py out.pkl J_shard.pkl ..."""
import sys, pickle, collections, mpmath as mp, sympy as sp
mp.mp.dps = 380
R = {}
for f in sys.argv[2:]: R.update(pickle.load(open(f, 'rb')))
bad = [i for i, v in R.items() if v[1] is None]; print('covers', len(R), 'failed', len(bad))
cls = collections.defaultdict(list)
for i, (t, re, im, r) in R.items():
    if re is not None: cls[t].append((i, mp.mpc(mp.mpf(re), mp.mpf(im))))
x = sp.Symbol('x')
def rat(v):
    if abs(v) < mp.mpf(10) ** -240: return sp.Integer(0)
    rel = mp.pslq([v, 1], maxcoeff=10 ** 160, maxsteps=10 ** 6)
    if not rel or rel[0] == 0: return None
    q = sp.Rational(-rel[1], rel[0])
    return q if abs(mp.mpf(q.p) / q.q - v) < mp.mpf(10) ** -200 else None
orbit = {}; log = []
for t in sorted(cls):
    L = cls[t]; J = [v for _, v in L]
    sep = min((abs(a - b) for k, a in enumerate(J) for b in J[k + 1:]), default=mp.mpf(1))
    c = [mp.mpc(1)]
    for v in J: c = [a - v * b for a, b in zip(c + [0], [0] + c)]
    co = []
    for a in c:
        re, im = rat(a.real), rat(a.imag)
        if re is None or im is None: co = None; break
        co.append(re + sp.I * im)
    if co is None:
        log.append((t, len(L), 'unrecognized', float(sep))); continue
    poly = sp.Poly(sum(co[k] * x ** (len(J) - k) for k in range(len(co))), x, extension=sp.I)
    _, fac = sp.factor_list(poly.as_expr(), x, extension=sp.I)
    degs = []
    for fpoly, e in fac:
        fp = sp.Poly(fpoly, x); d = fp.degree(); degs += [d] * e
        cf = [mp.mpc(str(sp.re(cc).evalf(80)), str(sp.im(cc).evalf(80))) for cc in fp.all_coeffs()]
        for i, v in L:
            val = mp.polyval(cf, v); scale = sum(abs(cc) * abs(v) ** (d - k) for k, cc in enumerate(cf))
            if abs(val) < mp.mpf(10) ** -40 * scale: orbit[i] = d
    log.append((t, len(L), sorted(degs), float(sep)))
for row in log: print(row)
pickle.dump(orbit, open(sys.argv[1], 'wb'))
print('covers with an orbit size:', len(orbit), collections.Counter(orbit.values()))
