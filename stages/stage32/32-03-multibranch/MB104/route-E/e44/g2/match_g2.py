"""E44 §8: g'=2 slice of the one-sided case.  For side covers p (degree n) with all ramification in {1,2}:
 M'(p) = simple preimages of {+-1} (label b) and {+-i} (label a): the 2g'+2 Weierstrass points of Y'.
 A solution pair needs a source Mobius mu with mu(M'(p2)) = M'(p1) label-wise, and >= jc0 common simple
 preimages of {0, inf} (label e = chi0) after mu.  Step 1: Mobius invariant of the 6-point set
 (sorted log|j| of the 15 four-point subsets) + KD-tree.  Step 2: explicit mu over label-compatible triples."""
import sys, os, pickle, itertools, numpy as np
from scipy.spatial import cKDTree
S = '/home/user/perfect-cuboid-game/stages/stage32/32-03-multibranch/MB104/route-E/slack0'
sys.path.insert(0, S + '/speedup-20261118'); sys.path.insert(0, S + '/fastmono-20261119'); sys.path.insert(0, S + '/degree8-20261120')
BP = [(0, 1), (1, 0), (1, 1), (-1, 1), (1j, 1), (-1j, 1)]
LAB = [0, 0, 1, 1, 2, 2]
def load(path, n):
    d = pickle.load(open(path, 'rb')); sols = np.asarray(d['sols']); ys = np.asarray(d['ys'])
    out = []
    for u in sols:
        p = u[:n + 1]; q = u[n + 1:2 * n + 2]; c = np.concatenate([d['fixed'], u[2 * n + 2:]])
        out.append((p, q, c, ys))
    return out
D4 = [(k, inv) for k in range(4) for inv in (0, 1)]
def image(cov, g):
    p, q, c, ys = cov; k, inv = g; w = 1j ** k
    if inv: p, q = w * q, p
    else: p = w * p
    # critical points stay, their branch indices move
    vals = [0, None, 1, -1, 1j, -1j]
    def im(x):
        if inv:
            x = None if x == 0 else (0 if x is None else 1 / x)
        return None if x is None else x * w
    def idx(v):
        for i, t in enumerate(vals):
            if (v is None and t is None) or (v is not None and t is not None and abs(v - t) < 1e-9): return i
    perm = [idx(im(v)) for v in vals]
    return (p, q, c, np.array([perm[y] for y in ys]))
def simple_pts(cov):
    """dict branch index -> array of simple preimages (finite; None marks infinity)"""
    p, q, c, ys = cov; n = len(p) - 1; out = {}
    for b, (z0, z1) in enumerate(BP):
        R = z1 * p - z0 * q                      # ascending coefficients
        R = np.trim_zeros(R[::-1], 'f')          # descending
        cr = [c[i] for i in range(len(c)) if ys[i] == b]
        for x in cr:
            for _ in range(2): R, _r = np.polydiv(R, np.array([1, -x]))
        r = np.roots(R) if len(R) > 1 else np.array([])
        pts = list(r)
        deg = len(R) - 1 + 2 * len(cr)
        if deg < n: pts += [None] * (n - deg)   # infinity
        out[b] = pts
    return out
def cr(a, b, c, d):
    return ((a - c) * (b - d)) / ((a - d) * (b - c))
def jinv(l):
    return 256 * (l * l - l + 1) ** 3 / (l * l * (l - 1) ** 2)
def invariant(W):
    js = [np.log(abs(jinv(cr(*W[list(s)])))) for s in itertools.combinations(range(len(W)), 4)]
    return np.sort(js)
def mob3(a, b):
    """Mobius sending a[0..2] to b[0..2] (finite points), as 2x2 matrix"""
    def to01inf(z):
        z1, z2, z3 = z
        return np.array([[z2 - z3, -z1 * (z2 - z3)], [z2 - z1, -z3 * (z2 - z1)]])
    A = to01inf(a); B = to01inf(b)
    return np.linalg.inv(B) @ A
def app(M, z): return (M[0, 0] * z + M[0, 1]) / (M[1, 0] * z + M[1, 1])
def prep(covs):
    rows = []
    for cov in covs:
        sp = simple_pts(cov)
        if any(x is None for b in (2, 3, 4, 5) for x in sp[b]): rows.append(None); continue
        W = np.array([x for b in (2, 3, 4, 5) for x in sp[b]], complex)
        L = np.array([LAB[b] for b in (2, 3, 4, 5) for x in sp[b]])
        E = [x for b in (0, 1) for x in sp[b]]
        rows.append((W, L, E))
    return rows
RKD = 1e-2
def run(c1, c2, jc0, tol=1e-3):
    r1 = prep(c1); r2 = prep(c2)
    k1 = [i for i, r in enumerate(r1) if r is not None and len(r[0]) == 6]
    k2 = [i for i, r in enumerate(r2) if r is not None and len(r[0]) == 6]
    print('usable', len(k1), '/', len(r1), len(k2), '/', len(r2), flush=True)
    V1 = np.array([invariant(r1[i][0]) for i in k1]); V2 = np.array([invariant(r2[i][0]) for i in k2])
    T = cKDTree(V2); cand = T.query_ball_point(V1, r=RKD)
    npair = sum(len(x) for x in cand); print('invariant-equal pairs', npair, flush=True)
    hits = []
    best = {}
    for a, lst in zip(k1, cand):
        W1, L1, E1 = r1[a]
        for bi in lst:
            b = k2[bi]; W2, L2, E2 = r2[b]
            for tri in itertools.permutations(range(6), 3):
                if any(L1[tri[k]] != L2[k] for k in range(3)): continue
                M = mob3(W2[:3], W1[list(tri)])
                img = app(M, W2)
                ok = all(min(abs(img[k] - W1[m]) for m in range(6) if L1[m] == L2[k]) < tol * (1 + abs(img[k])) for k in range(6))
                if not ok: continue
                E2i = [app(M, x) if x is not None else M[0, 0] / M[1, 0] for x in E2]
                common = sum(1 for x in E2i if any(y is not None and abs(x - y) < tol * (1 + abs(x)) for y in E1))
                best[(a, b)] = max(best.get((a, b), 0), common)
                if common >= jc0: hits.append((a, b, common, M))
    from collections import Counter
    print('W-matched pairs', len(best), 'chi0-common distribution', sorted(Counter(best.values()).items()), flush=True)
    print('hits', len(hits), flush=True)
    return hits, best
if __name__ == '__main__':
    pass
