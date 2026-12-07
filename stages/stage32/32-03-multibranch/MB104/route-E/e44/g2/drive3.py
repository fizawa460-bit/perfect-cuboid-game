"""like drive2 but records residuals (chordal) instead of a fixed tolerance"""
import sys, glob, pickle, numpy as np, itertools
sys.path.insert(0, '/tmp/g2m'); from match_g2 import *; from trivial import *
from collections import Counter
def allcovs(w, n):
    out = []
    for f in sorted(glob.glob(f'{w}/full_{n}_*.pkl')):
        base = load(f, n)
        for g in D4: out += [image(c, g) for c in base]
    return out
def chord(a, b): return abs(a - b) / np.sqrt((1 + abs(a) ** 2) * (1 + abs(b) ** 2))
which = sys.argv[1]
c9 = allcovs('/tmp/g2/w9', 9); c10 = allcovs('/tmp/g2/w10', 10)
A, B, jc0 = (c9, c10, 15) if which == '910' else (c10, c10, 16)
r1 = prep(A); r2 = prep(B)
V1 = np.array([invariant(r[0]) for r in r1]); V2 = np.array([invariant(r[0]) for r in r2])
T = cKDTree(V2); cand = T.query_ball_point(V1, r=1e-2)
print('invariant-near pairs', sum(len(x) for x in cand), flush=True)
out = []
for a, lst in enumerate(cand):
    W1, L1, E1 = r1[a]; E1f = [y for y in E1 if y is not None]
    for b in lst:
        W2, L2, E2 = r2[b]
        for tri in itertools.permutations(range(6), 3):
            if any(L1[tri[k]] != L2[k] for k in range(3)): continue
            M = mob3(W2[:3], W1[list(tri)]); img = app(M, W2)
            resW = max(min(chord(img[k], W1[m]) for m in range(6) if L1[m] == L2[k]) for k in range(6))
            if resW > 1e-3: continue
            Ei = [app(M, x) for x in E2 if x is not None]
            rE = sorted(min(chord(x, y) for y in E1f) for x in Ei)
            res = max(resW, rE[jc0 - 1])
            if not np.isfinite(res): continue
            out.append((res, a, b, resW, rE[jc0 - 1]))
out.sort()
print('W-near (pair,mu):', len(out))
h = Counter(int(np.floor(np.log10(max(o[0], 1e-16)))) for o in out); print('log10 residual histogram', sorted(h.items()))
# triviality on the best ones
nt = []
for res, a, b, rw, re in out:
    if res > 1e-6: break
    W1, L1, E1 = r1[a]; W2, L2, E2 = r2[b]
    triv = False
    for tri in itertools.permutations(range(6), 3):
        if any(L1[tri[k]] != L2[k] for k in range(3)): continue
        M = mob3(W2[:3], W1[list(tri)])
        if max(min(chord(app(M, W2)[k], W1[m]) for m in range(6)) for k in range(6)) < 1e-6 and is_trivial(A[a], B[b], M): triv = True; break
    if not triv: nt.append((res, a, b))
print('residual<1e-6 non-trivial:', len(nt), nt[:10])
pickle.dump({'out': out[:5000], 'nt': nt}, open(f'/tmp/g2m/res3_{which}.pkl', 'wb'))
