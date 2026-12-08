"""Parallel version of match3f for the self-match case (A == B): unordered pairs a<b only, PAR processes (fork)."""
import os, sys, pickle, itertools, time, numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/tmp/g4m'); sys.path.insert(0, '/tmp/g2m')
import match3f as M3
from match3 import invariants
from scipy.spatial import cKDTree
from refilt import bij
from trivial import is_trivial
NW = int(os.environ.get('NW', '8')); PAR = int(os.environ.get('PAR', '4'))
G = {}
def prep_chunk(rng):
    return M3.prep(G['A'][rng[0]:rng[1]], NW)
def pprep(A):
    G['A'] = A; N = len(A); st = max(1, N // (PAR * 20)); rg = [(s, min(N, s + st)) for s in range(0, N, st)]
    W, L, E, ok = [], [], [], []
    with Pool(PAR) as pool:
        for w, l, e, o in pool.imap(prep_chunk, rg): W += w; L += l; E += e; ok += list(o)
    return W, L, E, np.array(ok, bool)
def work(rng):
    WA, LA, EA, okA = G['P']; ia = G['ia']; out = []
    cl = G['TR'].query_ball_point(G['V'][rng[0]:rng[1]], r=1e-2); cand = {ka: cl[ka - rng[0]] for ka in range(*rng)}
    for ka in range(*rng):
        lst = [kb for kb in cand[ka] ]
        if not lst: continue
        # reuse match3f.run logic on a 1 x len(lst) block
        a = ia[ka]
        PA1 = ([WA[a]], [LA[a]], [EA[a]], np.array([True]))
        PB1 = ([WA[ia[k]] for k in lst], [LA[ia[k]] for k in lst], [EA[ia[k]] for k in lst], np.ones(len(lst), bool))
        r = run_block(PA1, PB1, NW, G['jc0'])
        for (res, _, j, sw, Mm) in r:
            b = ia[lst[j]]; L2 = M3.SW[LA[b]] if sw else LA[b]
            rb = bij(Mm, WA[a], LA[a], WA[b], L2, EA[a], EA[b], G['jc0'])
            if rb < 1e-3: out.append((res, a, b, sw, Mm, rb))
    return out
def run_block(PA, PB, nw, jc0, tol=1e-3):
    WA, LA, EA, _ = PA; WB, LB, EB, _ = PB; out = []
    W1, L1, E1 = WA[0], LA[0], EA[0]
    for b in range(len(WB)):
        W2, E2 = WB[b], EB[b]
        for sw in (0, 1):
            L2 = M3.SW[LB[b]] if sw else LB[b]
            for tri in itertools.permutations(range(nw), 3):
                if any(L1[tri[k]] != L2[k] for k in range(3)): continue
                Mm = M3.mob3(W2[:3], W1[list(tri)]); img = M3.app(Mm, W2)
                D = M3.chord(img[:, None], W1[None, :]); D[L2[:, None] != L1[None, :]] = 9
                rw = D.min(1).max()
                if not np.isfinite(rw) or rw > tol: continue
                Ei = M3.app(Mm, E2); rE = np.sort(M3.chord(Ei[:, None], E1[None, :]).min(1))
                if len(rE) < jc0: continue
                res = max(rw, rE[jc0 - 1])
                if np.isfinite(res) and res < tol: out.append((res, 0, b, sw, Mm))
    return out
if __name__ == '__main__':
    n, jc0, outf = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; files = sys.argv[4:]
    t = time.time(); A = [c for f in files for c in M3.get(f, n)]
    P = pprep(A); ia = np.nonzero(P[3])[0]
    V = np.concatenate([invariants([P[0][i] for i in ia[s:s + 50000]], NW) for s in range(0, len(ia), 50000)])
    TR = cKDTree(V); cand = None
    npair = int(sum(TR.query_ball_point(V[s:s + 50000], r=1e-2, return_length=True).sum() for s in range(0, len(ia), 50000)))
    print('A', len(A), 'usable', len(ia), 'unordered near pairs', npair, 'prep', round(time.time() - t), flush=True)
    G.update(A=A, P=P, ia=ia, TR=TR, V=V, jc0=jc0)
    N = len(ia); step = max(1, N // (PAR * 50)); rngs = [(s, min(N, s + step)) for s in range(0, N, step)]
    out = []
    with Pool(PAR) as pool:
        for k, r in enumerate(pool.imap_unordered(work, rngs)):
            out += r
            if k % 20 == 0: print('chunk', k, '/', len(rngs), 'hits', len(out), round(time.time() - t), flush=True)
    out.sort(key=lambda x: x[0]); print('hits<1e-3', len(out), 'time', round(time.time() - t), flush=True)
    pickle.dump(out, open(outf, 'wb'))
