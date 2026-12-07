import os, sys, pickle, numpy as np, collections
sys.path.insert(0,'/tmp/g4m'); sys.path.insert(0,'/tmp/g2m')
from scipy.optimize import linear_sum_assignment as lsa
from match3f import get, prep, SW
from match_g2 import app
NW = int(os.environ.get('NW', '8'))
from match3 import chord
def bij(M, W1, L1, W2, L2, E1, E2, jc0):
    D = chord(app(M, W2)[:, None], W1[None, :]); D[L2[:, None] != L1[None, :]] = 9
    r, c = lsa(D); rw = D[r, c].max()
    DE = chord(app(M, E2)[:, None], E1[None, :]); r, c = lsa(DE); v = np.sort(DE[r, c])
    return max(rw, v[jc0 - 1]) if len(v) >= jc0 else 9
if __name__ == '__main__':
    nA, nB, jc0, res = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    rest = sys.argv[5:]; k = rest.index('--'); fa, fb = rest[:k], rest[k + 1:]
    A = [c for f in fa for c in get(f, nA)]; B = A if fa == fb else [c for f in fb for c in get(f, nB)]
    H = pickle.load(open(res, 'rb'))
    ia = sorted(set(h[1] for h in H)); ib = sorted(set(h[2] for h in H))
    PA = dict(zip(ia, zip(*prep([A[i] for i in ia], NW)[:3]))); PB = dict(zip(ib, zip(*prep([B[i] for i in ib], NW)[:3])))
    out = []
    for h in H:
        r, a, b, sw, M = h[:5]; W1, L1, E1 = PA[a]; W2, L2, E2 = PB[b]; L2 = SW[L2] if sw else L2
        rb = bij(M, W1, L1, W2, L2, E1, E2, jc0)
        if rb < 1e-3: out.append(h[:5] + (rb,))
    print('hits', len(H), 'bijective<1e-3', len(out), 'pairs', len(set((x[1], x[2]) for x in out)))
    pickle.dump(out, open(res.replace('.pkl', '_b.pkl'), 'wb'))
