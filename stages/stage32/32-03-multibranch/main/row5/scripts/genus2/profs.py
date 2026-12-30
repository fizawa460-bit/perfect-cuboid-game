import sys, itertools
from hurwitz_char import C
from math import factorial
from fractions import Fraction
g1 = [0, 1, 4, 5, 3, 2]; g2 = [2, 3, 1, 0, 4, 5]
G = {tuple(range(6))}; fr = [tuple(range(6))]
while fr:
    nf = []
    for p in fr:
        for g in (g1, g2):
            q = tuple(g[p[i]] for i in range(6))
            if q not in G: G.add(q); nf.append(q)
    fr = nf
assert len(G) == 24
n = int(sys.argv[1]); reps = []
seen = set()
for t in itertools.product(range(n // 2 + 1), repeat=6):
    if sum(t) != 2 * n - 2: continue
    if not any(t[a] + t[b] == 1 for a, b in ((0, 1), (2, 3), (4, 5))): continue
    orb = set()
    for g in G:
        s = [0] * 6
        for i in range(6): s[g[i]] = t[i]
        orb.add(tuple(s))
    key = min(orb)
    if key in seen: continue
    seen.add(key)
    r = max(o for o in orb if o[0] == 0 and o[1] == 1)
    h = Fraction(C(n, r), factorial(n))
    if h > 0: reps.append((r, float(h), len(orb)))
for r in reps: print(','.join(map(str, r[0])), r[1], r[2])
