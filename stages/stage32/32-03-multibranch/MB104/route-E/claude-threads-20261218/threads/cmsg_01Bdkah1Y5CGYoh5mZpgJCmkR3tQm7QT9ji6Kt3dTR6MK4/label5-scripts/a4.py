"""Nets whose S4-type set lies in a coset of A4 (C''-types within a coset of A3, e.g. {id, c, c^2} or {tau0, tau1, tau2}).
Enumerate Theta subset A4 with id in Theta, |Theta| >= 2, up to conjugation by S4 and left translation by elements of Theta."""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import octa as g
from dualS import solve
from verify import free
from cosets import axisperm
A4 = [i for i in range(24) if g.order(i) in (1, 3) or (g.order(i) == 2 and axisperm(i) == (0, 1, 2))]
assert len(A4) == 12
seen = set(); worst = {}
for r in range(1, 12):
    for rest in itertools.combinations([p for p in A4 if p != g.ID], r):
        T = (g.ID,) + rest
        canon = min(tuple(sorted(g.mul(h, g.mul(g.inv(a), g.mul(t, g.inv(h)))) for t in T)) for a in T for h in range(24))
        if canon in seen: continue
        seen.add(canon)
        st, D, info = solve(T)
        n = len(T)
        if n not in worst or D > worst[n][0] + 1e-9: worst[n] = (D, T, free(T))
    print("|Theta|=%2d classes so far %4d  worst D' = %.4f  free=%s" % (r + 1, len(seen), worst[r + 1][0], worst[r + 1][2]), flush=True)
print("max over all subsets of A4: D' = %.4f" % max(v[0] for v in worst.values()))
