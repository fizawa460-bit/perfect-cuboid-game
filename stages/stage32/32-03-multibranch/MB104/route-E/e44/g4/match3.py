"""E44 §9: g'=3 slice matching (generic g').  Side A = base covers (one per D4 orbit of profiles), side B = all D4 images
(a common target symmetry maps solutions to solutions, so A need not be imaged).  Key: Weierstrass points of Y'
(2g'+2 simple preimages of {+-1,+-i}) equal up to a source Mobius, label-wise; then >= jc0 common simple preimages
of {0, inf}.  Residuals in chordal metric; candidates with residual < 1e-3 are re-checked at 50 digits."""
import sys, glob, pickle, itertools, numpy as np
from scipy.spatial import cKDTree
sys.path.insert(0, '/tmp/g2m')
from match_g2 import load, image, D4, simple_pts, mob3, app, LAB
def chord(a, b): return np.abs(a - b) / np.sqrt((1 + np.abs(a) ** 2) * (1 + np.abs(b) ** 2))
def covers(w, n, images):
    out = []; src = []
    for f in sorted(glob.glob(f'{w}/full_{n}_*.pkl')):
        base = load(f, n)
        for g in (D4 if images else [(0, 0)]):
            out += [image(c, g) for c in base]; src += [(f, i, g) for i in range(len(base))]
    return out, src
def prep(covs, nw):
    W = []; L = []; E = []; ok = []
    for cov in covs:
        sp = simple_pts(cov)
        w = [x for b in (2, 3, 4, 5) for x in sp[b]]
        if len(w) != nw or any(x is None for x in w): ok.append(False); W.append(None); L.append(None); E.append(None); continue
        ok.append(True); W.append(np.array(w, complex)); L.append(np.array([LAB[b] for b in (2, 3, 4, 5) for x in sp[b]]))
        E.append(np.array([x for b in (0, 1) for x in sp[b] if x is not None], complex))
    return W, L, E, np.array(ok)
def invariants(W, nw):
    S = np.array(list(itertools.combinations(range(nw), 4)))
    Wm = np.array([w for w in W])
    a, b, c, d = (Wm[:, S[:, k]] for k in range(4))
    l = (a - c) * (b - d) / ((a - d) * (b - c))
    j = 256 * (l * l - l + 1) ** 3 / (l * l * (l - 1) ** 2)
    v = np.sort(np.log(np.abs(j)), axis=1)
    if v.shape[1] > 40: v = v[:, np.linspace(0, v.shape[1] - 1, 30).astype(int)]   # sorted quantiles: still Mobius- and order-invariant
    return v
def run(A, B, nw, jc0, rkd=1e-2, tol=1e-3):
    WA, LA, EA, okA = prep(A, nw); WB, LB, EB, okB = prep(B, nw)
    ia = np.nonzero(okA)[0]; ib = np.nonzero(okB)[0]
    print('usable', len(ia), '/', len(A), len(ib), '/', len(B), flush=True)
    VA = invariants([WA[i] for i in ia], nw); VB = invariants([WB[i] for i in ib], nw)
    T = cKDTree(VB); cand = T.query_ball_point(VA, r=rkd)
    print('invariant-near pairs', sum(len(x) for x in cand), flush=True)
    out = []
    for ka, lst in enumerate(cand):
        a = ia[ka]; W1, L1, E1 = WA[a], LA[a], EA[a]
        for kb in lst:
            b = ib[kb]; W2, L2, E2 = WB[b], LB[b], EB[b]
            for tri in itertools.permutations(range(nw), 3):
                if any(L1[tri[k]] != L2[k] for k in range(3)): continue
                M = mob3(W2[:3], W1[list(tri)]); img = app(M, W2)
                D = chord(img[:, None], W1[None, :]); D[L2[:, None] != L1[None, :]] = 9
                rw = D.min(1).max()
                if not np.isfinite(rw) or rw > tol: continue
                Ei = app(M, E2); rE = np.sort(chord(Ei[:, None], E1[None, :]).min(1))
                if len(rE) < jc0: continue
                res = max(rw, rE[jc0 - 1])
                if np.isfinite(res) and res < tol: out.append((res, a, b, M))
    out.sort(key=lambda x: x[0])
    return out
