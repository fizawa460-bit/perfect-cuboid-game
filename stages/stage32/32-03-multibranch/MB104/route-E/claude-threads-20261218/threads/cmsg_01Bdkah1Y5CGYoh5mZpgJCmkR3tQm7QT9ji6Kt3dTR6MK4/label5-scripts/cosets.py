"""D' for nets whose S4-type set lies in one or two K4-cosets (i.e. the adjacent good components show at most one / two
C''-types phi_g in S3 = S4/K4).  Theta ranges over all subsets (|Theta| >= 2) of K4 u gK4 containing id (left-translate so)."""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import octa as g
from dualS import solve
from verify import free
K4 = [i for i in range(24) if g.order(i) in (1, 2) and g.KIND[g.pts[g.FIX[i][0]]] == 'v' or i == g.ID] if False else None
def axisperm(i):
    import numpy as np
    M = abs(g.G[i]); return tuple(int(np.argmax(M[:, j])) for j in range(3))
K4 = [i for i in range(24) if axisperm(i) == (0, 1, 2)]
assert len(K4) == 4
reps = {}
for i in range(24):
    k = axisperm(i)
    reps.setdefault(k, i)
def coset(gi): return sorted(set(g.mul(gi, k) for k in K4))
if __name__ == '__main__':
  res = {}
  for k, gi in sorted(reps.items()):
      pool = sorted(set(K4) | set(coset(gi)))
      worst = (0, None)
      seen = set()
      for r in range(1, len(pool)):
          for rest in itertools.combinations([p for p in pool if p != g.ID], r):
              T = (g.ID,) + rest
              canon = tuple(sorted(T))
              if canon in seen: continue
              seen.add(canon)
              st, D, info = solve(T)
              if D > worst[0] + 1e-9: worst = (D, T)
      lab = 'K4 only' if gi in K4 else ('K4 + 3-cycle coset' if g.order(gi) == 3 else 'K4 + transposition coset')
      res.setdefault(lab, []).append((round(worst[0], 4), [g.order(t) for t in worst[1]], free(worst[1])))
      print(lab, k, "worst D' = %.4f" % worst[0], "Theta orders", [g.order(t) for t in worst[1]], "free", free(worst[1]), flush=True)
