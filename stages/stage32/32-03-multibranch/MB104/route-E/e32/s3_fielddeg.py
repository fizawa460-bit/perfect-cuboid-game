"""E32 S3: degree of the field of moduli (proxy) of slack-0 covers.
Refine a cover (p, q, anchors) from all_n.pkl to DPS digits (Gauss-Newton), compute the Mobius-invariant
J = sum over 4-subsets of cone points of 1/(j(lambda) + 1)   (j = elliptic j of the cross ratio, symmetric in the 4 points),
which lies in the field of moduli over Q(i) (Gal(Qbar/Q(i)) fixes B pointwise). Then search a polynomial over Z for
Re J + sqrt(2) Im J ... no: search integer relations among 1, J, ..., J^d for real and imaginary parts at once.
usage: python3 -I s3_fielddeg.py all_n.pkl DPS MAXDEG idx1 idx2 ...
"""
import sys, pickle, itertools, numpy as np, mpmath as mp
D = pickle.load(open(sys.argv[1], 'rb')); dps = int(sys.argv[2]); maxdeg = int(sys.argv[3]); idxs = [int(a) for a in sys.argv[4:]]
mp.mp.dps = dps
BP = [(0, 1), (1, 0), (1, 1), (-1, 1), (1j, 1), (-1j, 1)]
def refine(p, q, an):
    n = len(p) - 1; N1 = n + 1
    dbl = [(y, z) for y in range(6) for z in an[y][1]]
    assert all(z is not None for _, z in dbl), 'double point at infinity'
    X = [mp.mpc(complex(c)) for c in p] + [mp.mpc(complex(c)) for c in q] + [mp.mpc(complex(z)) for _, z in dbl]
    # fix scale: the largest coefficient of q
    kfix = int(np.argmax(np.abs(np.array(q, complex)))); vfix = X[N1 + kfix]
    def F(X):
        P, Q = X[:N1], X[N1:2 * N1]; out = []
        for t, (y, _) in enumerate(dbl):
            r = X[2 * N1 + t]; bn, bd = BP[y]; G = [bd * P[i] - bn * Q[i] for i in range(N1)]
            out.append(mp.polyval(G[::-1], r)); out.append(mp.polyval([i * G[i] for i in range(N1 - 1, 0, -1)], r))
        out.append(X[N1 + kfix] - vfix); return mp.matrix(out)
    for it in range(40):
        f0 = F(X); res = mp.norm(f0)
        if res < mp.mpf(10) ** (-(dps - 15)): break
        h = mp.mpf(10) ** (-dps // 2); M = mp.matrix(len(f0), len(X))
        for j in range(len(X)):
            Y = list(X); Y[j] += h; fj = F(Y)
            for i in range(len(f0)): M[i, j] = (fj[i] - f0[i]) / h
        JT = M.H; step = JT * mp.lu_solve(M * JT, f0); X = [X[i] - step[i] for i in range(len(X))]
    return X[:N1], X[N1:2 * N1], res, it
def cones(P, Q, an):
    n = len(P) - 1; pts = []
    for y in range(6):
        bn, bd = BP[y]; G = [bd * P[i] - bn * Q[i] for i in range(n + 1)]
        while abs(G[-1]) < mp.mpf(10) ** (-dps // 3): G = G[:-1]
        for z in an[y][0]:
            if z is None: pts.append((mp.mpf(1), mp.mpf(0))); continue
            r = mp.mpc(complex(z))
            for _ in range(60):
                v = mp.polyval(G[::-1], r); d = mp.polyval([i * G[i] for i in range(len(G) - 1, 0, -1)], r); r -= v / d
            pts.append((r, mp.mpf(1)))
    return pts
def jinv(a, b, c, d):
    w = lambda u, v: u[0] * v[1] - u[1] * v[0]
    lam = (w(a, c) * w(b, d)) / (w(a, d) * w(b, c))
    return 256 * (lam ** 2 - lam + 1) ** 3 / (lam ** 2 * (lam - 1) ** 2)
for ix in idxs:
    p, q, an, aut = D['all'][ix]
    try: P, Q, res, it = refine(p, q, an)
    except Exception as e: print(ix, 'refine failed', e); continue
    pts = cones(P, Q, an)
    J = sum(1 / (jinv(*s) + 1) for s in itertools.combinations(pts, 4))
    found = None
    for d in range(1, maxdeg + 1):
        v = [(J ** k).real + mp.sqrt(2) * (J ** k).imag for k in range(d + 1)]
        rel = mp.pslq(v, maxcoeff=10 ** (dps // (2 * d + 2)), maxsteps=10 ** 6)
        if rel:
            chk = abs(sum(r * J ** k for k, r in enumerate(rel)))
            if chk < mp.mpf(10) ** (-dps // 2): found = (d, rel); break
    print(ix, 'aut', aut, 'res', mp.nstr(res, 3), 'it', it, 'J', mp.nstr(J, 15), 'deg/Q', found[0] if found else '>%d' % maxdeg, flush=True)
