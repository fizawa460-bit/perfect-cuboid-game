"""Fast version of match3: D4 images of a cover have the same source point sets; the target symmetry only relabels
{+-1} <-> {+-i} (rotation by i) or keeps the labels (inversion, rotation by -1).  So the Mobius-invariant key is the
same for all 8 images: match base vs base, then try both label maps (identity, swap 1<->2)."""
import os, sys, glob, pickle, itertools, time, numpy as np
from scipy.spatial import cKDTree
sys.path.insert(0, '/tmp/g4m'); sys.path.insert(0, '/tmp/g2m')
from match_g2 import load, simple_pts, mob3, app, LAB
NW = int(os.environ.get('NW', '8'))
from match3 import chord, invariants
from ckload import load_ckpt
def get(path, n): return load(path, n) if '/full_' in path else load_ckpt(path, n)
def prep(covs, nw):
    W = []; L = []; E = []; ok = []
    for cov in covs:
        sp = simple_pts(cov); w = [x for b in (2, 3, 4, 5) for x in sp[b]]
        if len(w) != nw or any(x is None for x in w): ok.append(False); W.append(None); L.append(None); E.append(None); continue
        ok.append(True); W.append(np.array(w, complex)); L.append(np.array([LAB[b] for b in (2, 3, 4, 5) for x in sp[b]]))
        E.append(np.array([x for b in (0, 1) for x in sp[b] if x is not None], complex))
    return W, L, E, np.array(ok)
SW = np.array([0, 2, 1])
def run(PA, PB, nw, jc0, rkd=1e-2, tol=1e-3, same=False):
    WA, LA, EA, okA = PA; WB, LB, EB, okB = PB
    ia = np.nonzero(okA)[0]; ib = np.nonzero(okB)[0]
    VA = invariants([WA[i] for i in ia], nw); VB = invariants([WB[i] for i in ib], nw)
    cand = cKDTree(VB).query_ball_point(VA, r=rkd)
    print('usable', len(ia), len(ib), 'invariant-near pairs', sum(len(x) for x in cand), flush=True)
    out = []
    for ka, lst in enumerate(cand):
        a = ia[ka]; W1, L1, E1 = WA[a], LA[a], EA[a]
        for kb in lst:
            b = ib[kb]; W2, E2 = WB[b], EB[b]
            for sw in (0, 1):
                L2 = SW[LB[b]] if sw else LB[b]
                for tri in itertools.permutations(range(nw), 3):
                    if any(L1[tri[k]] != L2[k] for k in range(3)): continue
                    M = mob3(W2[:3], W1[list(tri)]); img = app(M, W2)
                    D = chord(img[:, None], W1[None, :]); D[L2[:, None] != L1[None, :]] = 9
                    rw = D.min(1).max()
                    if not np.isfinite(rw) or rw > tol: continue
                    Ei = app(M, E2); rE = np.sort(chord(Ei[:, None], E1[None, :]).min(1))
                    if len(rE) < jc0: continue
                    res = max(rw, rE[jc0 - 1])
                    if np.isfinite(res) and res < tol: out.append((res, a, b, sw, M))
    out.sort(key=lambda x: x[0]); return out
if __name__ == '__main__':
    # match3f.py nA nB jc0 out filesA -- filesB
    nA, nB, jc0, outf = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    rest = sys.argv[5:]; k = rest.index('--'); fa, fb = rest[:k], rest[k + 1:]
    t = time.time(); A = [c for f in fa for c in get(f, nA)]
    B = A if fb == fa else [c for f in fb for c in get(f, nB)]
    PA = prep(A, NW); PB = PA if B is A else prep(B, NW)
    print('A', len(A), 'B', len(B), 'prep', round(time.time() - t), flush=True)
    res = run(PA, PB, NW, jc0)
    print('hits<1e-3', len(res), 'time', round(time.time() - t), flush=True)
    pickle.dump(res, open(outf, 'wb'))
