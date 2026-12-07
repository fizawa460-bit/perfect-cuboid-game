import sys, pickle, numpy as np
sys.path.insert(0,'/tmp/g4m'); sys.path.insert(0,'/tmp/g2m')
from scipy.optimize import linear_sum_assignment as lsa
from match3f import get
from match_g2 import app
from match3 import chord
nA, nB, res = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
rest = sys.argv[4:]; k = rest.index('--'); fa, fb = rest[:k], rest[k+1:]
A = [c for f in fa for c in get(f, nA)]; B = A if fa == fb else [c for f in fb for c in get(f, nB)]
H = pickle.load(open(res, 'rb')); out = []
for h in H:
    a, b = h[1], h[2]; s, M = h[-2], h[-1]
    c1 = np.asarray(A[a][2]); c2 = np.asarray(B[b][2])
    D = chord(app(M, c2)[:, None], c1[None, :]); r, c = lsa(D); cr = D[r, c].max()
    out.append((s, cr) + tuple(h[:4]))
s = np.array([x[0] for x in out]); cr = np.array([x[1] for x in out])
print('crit residual hist', np.histogram(np.log10(cr), bins=np.arange(-16, 0.01, 1))[0])
H2, xe, ye = np.histogram2d(np.log10(s), np.log10(cr), bins=[np.arange(-16, -1.99, 2), np.arange(-16, 0.01, 2)])
print('rows: match residual 1e-16..1e-2 by 2; cols: crit residual 1e-16..1 by 2'); print(H2.astype(int))
cand = [x for x in out if x[1] > 1e-2]
print('crit residual > 1e-2:', len(cand), 'pairs', len(set((x[3], x[4]) for x in cand)))
for x in sorted(cand)[:15]: print('match %.1e crit %.1e a %d b %d sw %d' % (x[0], x[1], x[3], x[4], x[5]))
pickle.dump(out, open(res.replace('.pkl', '_c.pkl'), 'wb'))
