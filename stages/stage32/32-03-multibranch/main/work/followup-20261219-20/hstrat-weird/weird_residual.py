#!/usr/bin/env python3
"""W1 follow-up (same gate): residual polynomials of Newton segments at
ell=5 (and ell=3 for largest factor). If a segment has integer slope and
separable residual, roots in that valuation class are unramified over
Q_ell after scaling (e=1, residue degrees = residual factor degrees),
so inertia orbits there have size 1. Repeated residual factors leave
e undetermined by Newton alone. Control: U=-1 deg21 slope-5/3 segment
residual proportional to (T-1)^4 (q21 record)."""
from fractions import Fraction
import sympy as sp
exec(open('weird_combos.py').read().split("all_factors = {}")[0])

T = sp.symbols('T')
def residual(poly, ell, seg):
    (x1, y1), (x2, y2) = seg
    coeffs = poly.all_coeffs()[::-1]
    length = x2 - x1
    slope = Fraction(y2 - y1, length)
    # step in i where the line hits lattice points
    step = slope.denominator
    terms = {}
    for i in range(x1, x2 + 1):
        y = y1 + slope * (i - x1)
        if y.denominator != 1:
            continue
        c = coeffs[i]
        if c == 0 or vp(c, ell) != int(y):
            continue
        a = (int(c) // ell**int(y)) % ell
        terms[(i - x1) // step] = a
    expr = sum(a * T**k for k, a in terms.items())
    return slope, sp.Poly(expr, T, modulus=ell)

for U in [Fraction(-1), Fraction(2), Fraction(3), Fraction(-2),
          Fraction(5), Fraction(-3), Fraction(1, 2), Fraction(4)]:
    facs = load_factors(U)
    print('U=%s' % U)
    for f, m in facs:
        if f.degree() < 4:
            continue
        for ell in (5, 3) if f.degree() >= 21 else (5,):
            hull, segs = newton(f, ell)
            for seg in zip(hull, hull[1:]):
                slope, res = residual(f, ell, seg)
                fac = sp.factor_list(res.as_expr(), modulus=ell)[1]
                degs = sorted([(sp.Poly(g, T).degree(), mm) for g, mm in fac],
                              reverse=True)
                print('  deg=%d ell=%d seglen=%d slope=%s residual_deg=%d '
                      'factor(deg,mult)=%s' % (f.degree(), ell,
                      seg[1][0] - seg[0][0], slope, res.degree(), degs))
