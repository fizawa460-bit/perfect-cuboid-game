import sys, itertools
sys.path.insert(0, '.')
from hurwitz_char import C
from math import factorial
from fractions import Fraction
for n in range(6, int(sys.argv[1]) + 1):
    tot = Fraction(0); rows = []
    # pair (0,inf) sums to 1: (0,1) ; the other four k's sum to 2n-3, each <= n//2; up to swapping within pairs and the two other pairs
    seen = set()
    for a, b, c, d in itertools.product(range(n // 2 + 1), repeat=4):
        if a + b + c + d != 2 * n - 3: continue
        key = tuple(sorted([tuple(sorted((a, b))), tuple(sorted((c, d)))]))
        if key in seen: continue
        seen.add(key)
        t = (0, 1, a, b, c, d)
        h = Fraction(C(n, t), factorial(n)); tot += h; rows.append((t, float(h)))
    print(n, 'profiles', len(rows), 'sum H', float(tot), rows, flush=True)
