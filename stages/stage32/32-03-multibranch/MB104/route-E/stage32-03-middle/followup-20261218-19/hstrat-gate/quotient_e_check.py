"""Gate checks for quotient e_Q determination (2026-12-18).
Reads layer polynomials from repo clone (text only), computes Newton
polygons and residual factorizations at ell=5 for p=5 factors.
Orbit/fiber argument is in the accompanying note.
"""
import subprocess, sympy as sp
from fractions import Fraction
x, T = sp.symbols('x T')
R = 'stages/stage32/32-03-multibranch/MB104/route-E/'

def vp(c, p):
    if c == 0:
        return None
    c = sp.Rational(c)
    def v(n):
        n = abs(int(n)); t = 0
        while n % p == 0:
            n //= p; t += 1
        return t
    return v(c.p) - v(c.q)

def newton(poly, p):
    pts = [(k, vp(poly.nth(k), p)) for k in range(poly.degree() + 1)
           if poly.nth(k) != 0]
    hull = []
    for pt in pts:
        while len(hull) >= 2 and \
            (hull[-1][1] - hull[-2][1]) * (pt[0] - hull[-2][0]) >= \
            (pt[1] - hull[-2][1]) * (hull[-1][0] - hull[-2][0]):
            hull.pop()
        hull.append(pt)
    return hull

def residual(poly, p, k0, k1):
    v0, v1 = vp(poly.nth(k0), p), vp(poly.nth(k1), p)
    slope = Fraction(v1 - v0, k1 - k0); den = slope.denominator
    terms = {}
    for k in range(k0, k1 + 1):
        c = sp.Rational(poly.nth(k))
        if c == 0:
            continue
        v = vp(c, p)
        if v == v0 + slope * (k - k0) and (k - k0) % den == 0:
            unit = c / (p ** v) if v >= 0 else c * (p ** (-v))
            terms[(k - k0) // den] = int(unit.p % p) * pow(int(unit.q % p), -1, p) % p
    expr = sum(coef * T ** e for e, coef in terms.items())
    return sp.Poly(expr, T, domain=sp.GF(p))

for fn, deg in [('poly_5_0211.gp', 32), ('poly_5_1111.gp', 84)]:
    s = subprocess.check_output(
        ['git', '-C', '/home/hatch/workspace/stage32-work', 'show',
         'origin/main:' + R + 'e48/polys/' + fn], text=True)
    p = sp.Poly(sp.sympify(s.strip().replace('^', '**'), locals={'x': x}), x)
    pf = [sp.Poly(f, x) for f, e in sp.factor_list(p.as_expr())[1]
          if sp.Poly(f, x).degree() == deg][0]
    print(fn, 'factor degree', deg)
    for ell in [2, 3, 5]:
        hull = newton(pf, ell)
        print(' ell', ell, 'hull', hull)
        for (k0, v0), (k1, v1) in zip(hull, hull[1:]):
            res = residual(pf, ell, k0, k1)
            fl = sp.factor_list(res.as_expr(), domain=sp.GF(ell))[1]
            print('  seg', k0, k1, 'slope', Fraction(v1 - v0, k1 - k0),
                  'residual factor degrees',
                  [(sp.Poly(f, T).degree(), e) for f, e in fl])
