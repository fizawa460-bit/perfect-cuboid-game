"""E40: base-perturbation test for near-candidate pairs.

For a pair (p1, p2) with matched cone points x_k <-> y_k (k = 1..m, m = j + h), r_k(delta) = cr(x1,x2,x3,x_k) - cr(y1,y2,y3,y_k)
(k = 4..m) vanishes at delta = 0.  We compute the complex Jacobian J = dr/ddelta (rows k, 3 columns) by central differences
along the base family of deform.py, and report its singular values.  Expected for an 'accidental' coincidence: rank J = min(m-3, 3).
A zero row (or rank below that) means the coincidence survives the base deformation to first order in some/all directions.

usage: python3 pair_jac.py ALLPKL NEARPKL OUT.pkl [sample] [seed] [dps]
  ALLPKL: dict with 'reps' (query side, index fi) and 'all' (table side, index qi); NEARPKL: list (fi,qi,M,om,j,h,ii,jj)
"""
import sys, os, pickle, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mpmath as mp
import numpy as np
from deform import Cover, cr, base

ALL, NEAR, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
SAMPLE = int(sys.argv[4]) if len(sys.argv) > 4 else 0
SEED = int(sys.argv[5]) if len(sys.argv) > 5 else 1
mp.mp.dps = int(sys.argv[6]) if len(sys.argv) > 6 else 40
H = mp.mpf(10) ** (-(mp.mp.dps // 3))

A = pickle.load(open(ALL, 'rb'))
near = pickle.load(open(NEAR, 'rb'))
if isinstance(near, dict):
    near = near['bir']
idx = list(range(len(near)))
if SAMPLE and SAMPLE < len(near):
    random.Random(SEED).shuffle(idx)
    idx = sorted(idx[:SAMPLE])

MU = [[mp.mpc('0.31', '0.17'), mp.mpc(1)], [mp.mpc('-0.23', '0.41'), mp.mpc('0.87', '-0.12')]]   # source Mobius, moves inf away


def to_cover(entry):
    """numpy cover (p, q, an, aut) -> Cover in the variable t with z = MU(t); cone list in 'oddlist' order."""
    p, q, an, _ = entry
    n = len(p) - 1
    (al, be), (ga, de) = MU
    # P~(t) = sum p_m (al t + be)^m (ga t + de)^(n-m)
    def comp(c):
        out = [mp.mpc(0)] * (n + 1)
        for m in range(n + 1):
            # build (al t + be)^m (ga t + de)^(n-m) by repeated multiplication
            poly = [mp.mpc(1)]
            for _ in range(m):
                poly = mul(poly, [be, al])
            for _ in range(n - m):
                poly = mul(poly, [de, ga])
            for i in range(n + 1):
                out[i] += mp.mpc(complex(c[m])) * poly[i]
        return out
    P, Q = comp(p), comp(q)
    inv = lambda z: (-de / ga) if z is None else (de * z - be) / (-ga * z + al)
    hp = an.get('hp', {})
    cone = []
    for y in range(6):
        zs = hp.get(y) if hp.get(y) is not None and len(hp.get(y)) == len(an[y][0]) else an[y][0]
        for z in zs:
            cone.append((y, inv(None if z is None else (mp.mpc(*z) if isinstance(z, tuple) else mp.mpc(z)))))
    dbl = [(y, inv(None if v is None else mp.mpc(v))) for y in range(6) for v in an[y][1]]
    c = Cover(P, Q, dbl, cone)
    b0 = base([0, 0, 0])
    P2, Q2, dbl2, _ = c.newton(b0)                           # polish to full precision
    cone2 = c.cones_at(b0, P2, Q2, dbl2, cone)
    return Cover(P2, Q2, dbl2, cone2)


def mul(a, b):
    out = [mp.mpc(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


FCACHE = {}
def cone_at(cov, delta, steps=1):
    key = (id(cov), tuple(str(d) for d in delta), steps)
    if key not in FCACHE:
        FCACHE[key] = [z for _, z in cov.follow(delta, steps=steps)[3]]
    return FCACHE[key]


def resid(X, Y):
    x1, x2, x3 = X[:3]; y1, y2, y3 = Y[:3]
    return [cr(x1, x2, x3, X[k]) - cr(y1, y2, y3, Y[k]) for k in range(3, len(X))]


DELTAS = [[mp.mpc('0.043', '0.021'), mp.mpc('-0.031', '0.017'), mp.mpc('0.025', '-0.038')],
          [mp.mpc('-0.027', '0.035'), mp.mpc('0.019', '0.044'), mp.mpc('-0.041', '-0.012')]]
TOL = mp.mpf(10) ** (-(mp.mp.dps // 2))


def cone_at_f(cov, delta):
    return cone_at(cov, delta, steps=8)


def mob3(x, y):
    """Mobius M with M(x_k) = y_k, k = 0..2 (as a function)."""
    def to01(a, b, c):          # map a->0, b->inf, c->1
        return lambda z: ((z - a) * (c - b)) / ((z - b) * (c - a))
    f = to01(*x); g = to01(*y)
    # g^{-1}(w): solve (z - y0)(y2 - y1) / ((z - y1)(y2 - y0)) = w
    y0, y1, y2 = y
    def ginv(w):
        k = (y2 - y1) / (y2 - y0)
        return (w * y1 - k * y0) / (w - k)
    return lambda z: ginv(f(z))


def best_subset(X, Y):
    """largest set S of indices with a Mobius M, M(X_k) = Y_k for k in S (|S| >= 3 always)."""
    m = len(X); best = (3, (0, 1, 2))
    import itertools
    for t in itertools.combinations(range(m), 3):
        try:
            Mf = mob3([X[k] for k in t], [Y[k] for k in t])
            S = tuple(k for k in range(m) if k in t or abs(Mf(X[k]) - Y[k]) < TOL * (1 + abs(Y[k])))
        except ZeroDivisionError:
            continue
        if len(S) > best[0]:
            best = (len(S), S)
    return best


SCACHE = {}
def same_cover(c1, c2):
    key = (id(c1), id(c2))
    if key not in SCACHE:
        SCACHE[key] = _same_cover(c1, c2)
    return SCACHE[key]


def _same_cover(c1, c2):
    """True if some Mobius maps the cone set of c1 onto that of c2 preserving the base point of every cone point."""
    import itertools
    if [k for k, _ in c1.cone] != [k for k, _ in c2.cone]:
        return False
    X = c1.cone; Y = c2.cone
    t = (0, 1, 2)
    for u in itertools.permutations(range(len(Y)), 3):
        if any(Y[u[i]][0] != X[t[i]][0] for i in range(3)):
            continue
        Mf = mob3([X[i][1] for i in t], [Y[i][1] for i in u])
        ok = True
        for ix, (k, z) in enumerate(X):
            if ix in t:
                continue
            w = Mf(z)
            if not any(kk == k and abs(w - y) < TOL * (1 + abs(y)) for kk, y in Y):
                ok = False; break
        if ok:
            return True
    return False


cache = {}
def get(side, i):
    key = (side, i)
    if key not in cache:
        cache[key] = to_cover(A['reps'][i] if side == 0 else A['all'][i])
    return cache[key]

res = []
t0 = time.time()
for cnt, e in enumerate(idx):
    fi, qi, M, om, j, h, ii, jj = near[e]
    try:
        c1, c2 = get(0, fi), get(1, qi)
        lab = [0, 0, 1, 1, 2, 2]
        k1 = [c1.cone[i][0] for i in ii]; k2 = [c2.cone[i][0] for i in jj]
        same = [lab[a] == lab[b] for a, b in zip(k1, k2)]
        order = [k for k in range(len(ii)) if same[k]] + [k for k in range(len(ii)) if not same[k]]   # labelled first
        I = [ii[k] for k in order]; Jx = [jj[k] for k in order]
        X0 = [c1.cone[i][1] for i in I]; Y0 = [c2.cone[i][1] for i in Jx]
        r0 = max(abs(r) for r in resid(X0, Y0)) if len(I) > 3 else mp.mpf(0)
        Jm = np.zeros((len(I) - 3, 3), complex)
        for l in range(3):
            d = [0, 0, 0]; d[l] = H
            Xp = cone_at(c1, d); Yp = cone_at(c2, d)
            d[l] = -H
            Xm = cone_at(c1, d); Ym = cone_at(c2, d)
            rp = resid([Xp[i] for i in I], [Yp[i] for i in Jx]); rm = resid([Xm[i] for i in I], [Ym[i] for i in Jx])
            for k in range(len(rp)):
                Jm[k, l] = complex((rp[k] - rm[k]) / (2 * H))
        sv = np.linalg.svd(Jm, compute_uv=False) if Jm.size else np.zeros(0)
        rown = np.linalg.norm(Jm, axis=1)
        mind = min(abs(a - b) for ia, (_, a) in enumerate(c1.cone) for (_, b) in c1.cone[ia + 1:])
        mind2 = min(abs(a - b) for ia, (_, a) in enumerate(c2.cone) for (_, b) in c2.cone[ia + 1:])
        fam = []
        for d in DELTAS:
            Xd = cone_at_f(c1, d); Yd = cone_at_f(c2, d)
            fam.append(best_subset([Xd[i] for i in I], [Yd[i] for i in Jx]))
        res.append(dict(e=e, fi=fi, qi=qi, j=j, h=h, om=om, r0=float(r0), J=Jm, sv=sv, rown=rown,
                        nlab=sum(same), mind=float(min(mind, mind2)), fam=fam,
                        bases=([c1.cone[i][0] for i in I], [c2.cone[i][0] for i in Jx]),
                        pat=tuple(tuple(sum(1 for kk, _ in c.dbl if kk == k) for k in range(6)) for c in (c1, c2)),
                        same_cover=same_cover(c1, c2)))
    except Exception as ex:
        res.append(dict(e=e, fi=fi, qi=qi, j=j, h=h, om=om, err=repr(ex)))
    if cnt % 20 == 0:
        print(cnt, len(idx), '%.0fs' % (time.time() - t0), flush=True)
        pickle.dump(res, open(OUT, 'wb'))
pickle.dump(res, open(OUT, 'wb'))
print('done', len(res), '%.0fs' % (time.time() - t0))
