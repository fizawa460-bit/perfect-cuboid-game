"""Exact re-check (Fractions) of every LP certificate behind the two upper bounds of sub-label5 §2:
  all Theta inside two K4-cosets (id in Theta): D' <= 3;   all Theta inside A4 (up to symmetry): D' <= 11/3."""
import sys, os, itertools, random
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import octa as g
from dualS import solve
from verify import exact_check
from cosets import K4, reps, coset, axisperm
random.seed(5)
def run(sets, bound):
    worst, fails = Fr(0), 0
    for T in sets:
        st, D, info = solve(T)
        ex = exact_check(T, info['lam'])
        if ex is None: fails += 1; continue
        worst = max(worst, ex[0])
    return worst, fails, worst <= bound
two = set()
for k, gi in reps.items():
    pool = sorted(set(K4) | set(coset(gi)))
    for r in range(1, len(pool)):
        for rest in itertools.combinations([p for p in pool if p != g.ID], r): two.add((g.ID,) + rest)
print("two K4-cosets: %d sets, exact worst D' = %s, rounding failures %d, <= 3: %s" % ((len(two),) + run(sorted(two), Fr(3))), flush=True)
A4 = [i for i in range(24) if g.order(i) in (1, 3) or (g.order(i) == 2 and axisperm(i) == (0, 1, 2))]
seen, sets = set(), []
for r in range(1, 12):
    for rest in itertools.combinations([p for p in A4 if p != g.ID], r):
        T = (g.ID,) + rest
        canon = min(tuple(sorted(g.mul(h, g.mul(g.inv(a), g.mul(t, g.inv(h)))) for t in T)) for a in T for h in range(24))
        if canon not in seen: seen.add(canon); sets.append(T)
print("A4 (up to symmetry): %d sets, exact worst D' = %s, rounding failures %d, <= 11/3: %s" % ((len(sets),) + run(sets, Fr(11, 3))), flush=True)
