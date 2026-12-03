"""E35 R09: high-precision low-height invariant K of every cover in all_n.pkl (shard s of S).
K = sum_{y1<y2} w(y1,y2) * sum_{a!=b in F_y1, c!=d in F_y2} lambda(a,b;c,d)^2, F_y = all points over the y-th point of B
(cone and double points), w = fixed small integers.  K lies in the field of moduli over Q(i) (Gal(Qbar/Q(i)) fixes each
point of B, so it preserves every fibre).  Writes {index: (profile t, Re K, Im K, residual)}.
usage: python3 -I r09_jvalues.py all_n.pkl DPS s S out.pkl"""
import sys, pickle, itertools, mpmath as mp
a = sys.argv; s, S, out = int(a[3]), int(a[4]), a[5]
sys.argv = [a[0], a[1], a[2], '1']
exec(open(__file__.replace('r09_jvalues.py', 's3_fielddeg.py')).read().split('for ix in idxs:')[0])
W = {}; k = 0
for y1, y2 in itertools.combinations(range(6), 2): k += 1; W[(y1, y2)] = (3 * k + 1) % 7 + 1
def fibres(P, Q, an):
    n = len(P) - 1; F = {}
    for y in range(6):
        bn, bd = BP[y]; G = [bd * P[i] - bn * Q[i] for i in range(n + 1)]; dG = [i * G[i] for i in range(1, n + 1)]
        pts = []
        for kk, g in ((0, G), (1, dG)):
            for z in an[y][kk]:
                if z is None: pts.append(None); continue
                r = mp.mpc(complex(z))
                for _ in range(80):
                    v = mp.polyval(g[::-1], r); d = mp.polyval([i * g[i] for i in range(len(g) - 1, 0, -1)], r)
                    if d == 0: break
                    r -= v / d
                pts.append(r)
        F[y] = pts
    return F
def lam(a, b, c, d):
    if None in (a, b, c, d):  # point at infinity: drop the factors containing it
        f = lambda u, v: 1 if (u is None or v is None) else (u - v)
        return f(a, c) * f(b, d) / (f(a, d) * f(b, c))
    return (a - c) * (b - d) / ((a - d) * (b - c))
res = {}
for ix in range(s, len(D['all']), S):
    p, q, an, aut = D['all'][ix]
    t = tuple(len(an[y][1]) for y in range(6))
    try:
        P, Q, r, it = refine(p, q, an); F = fibres(P, Q, an)
        K = sum(W[(y1, y2)] * sum(lam(a_, b_, c_, d_) ** 2 for a_, b_ in itertools.permutations(F[y1], 2)
                                  for c_, d_ in itertools.permutations(F[y2], 2)) for y1, y2 in W)
        res[ix] = (t, mp.nstr(K.real, dps - 20), mp.nstr(K.imag, dps - 20), float(r))
    except Exception as e:
        res[ix] = (t, None, None, str(e))
    if len(res) % 5 == 0: pickle.dump(res, open(out, 'wb'))
pickle.dump(res, open(out, 'wb'))
