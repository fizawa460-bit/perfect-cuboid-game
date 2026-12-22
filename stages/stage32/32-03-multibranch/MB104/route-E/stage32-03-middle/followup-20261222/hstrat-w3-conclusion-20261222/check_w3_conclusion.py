#!/usr/bin/env python3
"""W3 conclusion (C1': centralizer = Sigma_O image) on the 3 premise
counterexamples (2026-12-22).

p=11: record only (unaudited PC numeric), no computation here.
003333 / 221111-8: d=1, so Sigma_O image is trivial and the conclusion
would require the centralizer C of G_O in Sym(O) to be trivial.
Both polynomials are even, so nu: r -> -r permutes the roots, is
nontrivial (constant term != 0, separable), and commutes with every
Galois element (sigma(-r) = -sigma(r)).  Hence nu in C, |C| >= 2 > 1:
the conclusion fails, under the same root=coordinate identification
the premise record used.  This script only re-checks the polynomial
facts (even / separable / irreducible over Q(i) / constant term).
Exact |C| is not needed and not claimed (|C| in {2,4,8}: semiregular,
divides 8, even).  sympy's galois_group supports degree <= 6 only,
so no brute-force centralizer gate is attempted here.

Polynomial texts are read with the previous script's own parser
(numbers, x, I, arithmetic only; never executed as code).
"""
import sys
sys.argv = [sys.argv[0], 'none']  # prevent stage execution on import
sys.path.insert(0, '/home/hatch/workspace/goals/stage32-03-middle-verification/agent_notes/hstrat-w3-small-20261222')
import check_w3_small as prev
import sympy as sp

x = sp.symbols('x')

def report(name, f):
    p = sp.Poly(f, x, extension=sp.I)
    even = all(p.nth(k) == 0 for k in range(1, 8, 2))
    sep = sp.gcd(p, p.diff()).degree() == 0
    fac = sp.factor_list(f, extension=sp.I)[1]
    degs = sorted(sp.Poly(g, x, extension=sp.I).degree() for g, e in fac for _ in range(e))
    const = p.nth(0)
    print(f'{name}: deg={p.degree()} even={even} separable={sep} '
          f'factor_degrees_Qi={degs} const_nonzero={const != 0}')
    assert even and sep and degs == [8] and const != 0
    print('  => nu: r -> -r is a nontrivial centralizer element; '
          'Sigma_O image is trivial (d=1), so C != Sigma_O image')

# 003333
poly, _ = prev.load('deg7/polys/poly7_003333_w0.gp')
assert all(i == 0 for r, i in poly.values()), 'expected rational coeffs'
f003333 = sum(sp.Rational(r.numerator, r.denominator) * x**e
              for e, (r, i) in poly.items())
report('p=7 003333', f003333)

# 221111 8-point factor: degree-4 factor h of g(y), f8 = h(x^2)
poly1111, _ = prev.load('polys/poly_5_1111.gp')
deg = max(poly1111)
g = sum(sp.Rational(poly1111[2*k][0].numerator, poly1111[2*k][0].denominator) * x**k
        for k in range(deg//2 + 1) if 2*k in poly1111)
hs = [h for h, e in sp.factor_list(g)[1] if sp.Poly(h, x).degree() == 4]
assert len(hs) == 1
report('p=5 221111-8', hs[0].subs(x, x**2))
print('OK')
