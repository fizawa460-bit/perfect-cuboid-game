"""Q16, l=3: decide e of the 9-root cluster by finding an element of K=Q(x) whose
3-adic valuation on those 9 roots has denominator 9.
z=x-1 (v=1/3 on the cluster), Y-1=(z^3-3)/3 (v=1/3), W_c=(Y-1)-c*z."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from polylib import *
from fractions import Fraction as Fr

def poly_z(coeffs_in_z):  # polynomial in z=x-1 -> polynomial in x
    out = [Fr(0)]
    zp = [Fr(1)]
    for c in coeffs_in_z:
        out = [ (out[i] if i < len(out) else 0) + c * (zp[i] if i < len(zp) else 0) for i in range(max(len(out), len(zp)))]
        zp = [Fr(0)] + zp
        zp = [zp[i] - (zp[i + 1] if i + 1 < len(zp) else 0) for i in range(len(zp))]  # times (x-1)
    return out

def val_profile(P, label):
    cp = frac_to_int_poly(charpoly_elem(F16, P))
    pts = [(i, vp(c, 3)) for i, c in enumerate(cp) if c]
    h = lower_hull(pts)
    segs = [((x2 - x1), Fraction(y1 - y2, x2 - x1)) for (x1, y1), (x2, y2) in zip(h, h[1:])]
    print(label, 'root valuations (count, v):', [(L, str(s)) for L, s in segs])
    return cp

val_profile(poly_z([Fr(0), Fr(1)]), 'z=x-1')
val_profile(poly_z([Fr(-1), 0, 0, Fr(1, 3)]), 'Y-1')
for c in [1, 2, -1, 4, -2]:
    val_profile(poly_z([Fr(-1), Fr(-c), 0, Fr(1, 3)]), 'W_c c=%d' % c)
