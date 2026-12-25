"""Q21, l=2: the 16-root cluster at centre 1 (v(x-1)=15/8, residual psi^2).
Record (factorpadic) says one factor of degree 16; e in {8,16}.  Probe with elements."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from polylib import *
from fractions import Fraction as Fr

def zpow_poly(k):  # (x-1)^k as poly in x
    p = [Fr(1)]
    for _ in range(k):
        p = [Fr(0)] + p
        p = [p[i] - (p[i + 1] if i + 1 < len(p) else 0) for i in range(len(p))]
    return p
def lin(*terms):
    n = max(len(t[1]) for t in terms)
    return [sum(c * (t[i] if i < len(t) else 0) for c, t in terms) for i in range(n)]
def prof(P, label, f=F21, p=2):
    cp = frac_to_int_poly(charpoly_elem(f, P))
    pts = [(i, vp(c, p)) for i, c in enumerate(cp) if c]
    h = lower_hull(pts)
    print(label, [((x2 - x1), str(Fraction(y1 - y2, x2 - x1))) for (x1, y1), (x2, y2) in zip(h, h[1:])])
z = zpow_poly(1)
prof(z, 'z')
Y1 = lin((Fr(1, 2 ** 15), zpow_poly(8)), (Fr(-1), [Fr(1)]))
prof(Y1, 'Y-1 (Y=z^8/2^15)')
def pm(a, b):
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r
one = [Fr(1)]
A1 = lin((Fr(1, 2), pm(Y1, Y1)), (Fr(-1), one)); prof(A1, '(Y-1)^2/2 - 1')
A2 = lin((Fr(1, 2 ** 8), pm(Y1, zpow_poly(4))), (Fr(-1), one)); prof(A2, '(Y-1)z^4/2^8 - 1')
