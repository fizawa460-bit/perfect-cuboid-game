import sys, pickle, numpy as np, itertools
sys.path.insert(0,'/tmp/g3m'); sys.path.insert(0,'/tmp/g2m')
from scipy.optimize import linear_sum_assignment as lsa
from match3f import get, SW
from match_g2 import simple_pts, mob3, app, LAB, BP
from match3 import chord
def newton(p, q, z0, z1, x):
    P=np.polynomial.polynomial
    R = z1*p - z0*q; dR = P.polyder(R)
    for _ in range(30):
        f = P.polyval(x, R); d = P.polyval(x, dR)
        if d == 0: break
        s = f/d; x = x - s
        if abs(s) < 1e-17*max(1,abs(x)): break
    return x
def pts(cov):
    p,q,c,ys = cov; sp = simple_pts(cov); out = {}
    for b in range(6):
        z0,z1 = BP[b]; out[b] = [None if x is None else newton(p,q,z0,z1,x) for x in sp[b]]
    W = np.array([x for b in (2,3,4,5) for x in out[b]], complex); L = np.array([LAB[b] for b in (2,3,4,5) for x in out[b]])
    E = np.array([x for b in (0,1) for x in out[b] if x is not None], complex)
    return W, L, E
def score(M, W1, L1, W2, L2, E1, E2, jc0):
    D = chord(app(M, W2)[:, None], W1[None, :]); D[L2[:, None] != L1[None, :]] = 9
    r, c = lsa(D); rw = D[r, c].max()
    DE = chord(app(M, E2)[:, None], E1[None, :]); r2, c2 = lsa(DE); v = np.sort(DE[r2, c2])
    return max(rw, v[jc0-1]), (r, c)
def refit(M, W1, L1, W2, L2, E1, E2, jc0):
    s, (r, c) = score(M, W1, L1, W2, L2, E1, E2, jc0); best = (s, M)
    # refit from every well-separated matched triple (8 choose 3), keep the best
    for t in itertools.combinations(range(len(r)), 3):
        M2 = mob3(W2[list(r[list(t)])], W1[list(c[list(t)])])
        s2, _ = score(M2, W1, L1, W2, L2, E1, E2, jc0)
        if s2 < best[0]: best = (s2, M2)
    return best
if __name__ == '__main__':
    nA, nB, jc0, res = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    rest = sys.argv[5:]; k = rest.index('--'); fa, fb = rest[:k], rest[k+1:]
    A = [c for f in fa for c in get(f, nA)]; B = A if fa == fb else [c for f in fb for c in get(f, nB)]
    H = pickle.load(open(res, 'rb')); cache = {}
    def P(S, i, key):
        if key not in cache: cache[key] = pts(S[i])
        return cache[key]
    out = []
    for h in H:
        r, a, b, sw, M = h[:5]
        W1, L1, E1 = P(A, a, ('A', a)); W2, L2, E2 = P(B, b, ('B', b)); L2 = SW[L2] if sw else L2
        s, M2 = refit(M, W1, L1, W2, L2, E1, E2, jc0)
        out.append(h + (s, M2))
    rr = np.array([x[-2] for x in out])
    print('refined residual hist', np.histogram(np.log10(rr), bins=np.arange(-16, -1.99, 1)))
    pickle.dump(out, open(res.replace('.pkl', '_r.pkl'), 'wb'))
