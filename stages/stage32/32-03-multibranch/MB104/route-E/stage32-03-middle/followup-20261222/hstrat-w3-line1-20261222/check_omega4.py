#!/usr/bin/env python3
"""Line-1 audit: Sigma-definition ambiguity for the two d=1 counterexamples.

221111 (p=5) 8-layer and 003333 (p=7) 8-block were counted with
Sigma=V4 (Omega=8, d=1), while the same type 221111's 168-layer is
counted with Sigma=D4 (168->21, d=8).  Sigma is by definition the
type-preserving subgroup of the base symmetries (quotient-poly record:
1111 type has D4 of order 8).  Both digit patterns (pairs
{0,inf},{1,-1},{i,-i} = (2,2)(1,1)(1,1) and (0,0)(3,3)(3,3)) are
preserved by rho: w->i*w (it fixes the first pair and swaps the two
equal pairs), so Sigma=D4 for both types, not V4.

Under D4, rho acts on the coordinate root r as r->-r (a0->-a0 under
rho; w0 likewise in the 003333 record's even polynomial), neg/iota fix
the 8 points, so Omega = O/<rho> has 4 points, d=2, and the quotient
polynomial is g(y) with f(x)=g(x^2).  This script checks, for g:
irreducibility over Q(i) (transitivity on Omega) and a mod-ell cycle
type [3,1] (a 3-cycle; ell=1 mod 4, both embeddings, separable, no
degree drop), which gives A4 <= G_Omega, hence primitivity on 4
points and |G_O| >= 12 > 8 = |O| (non-regularity).  That would move
both blocks from premise-counterexample to premise-confirmed, and
the centralizer element nu=r->-r is then exactly rho's image, so the
conclusion C = Sigma_O image is no longer refuted by nu.

Polynomial texts read with the previous script's own parser only.
"""
import sys
sys.argv = [sys.argv[0], 'none']
sys.path.insert(0, '/home/hatch/workspace/goals/stage32-03-middle-verification/agent_notes/hstrat-w3-small-20261222')
import check_w3_small as prev
import sympy as sp

x = sp.symbols('x')

def rat(fr):
    return sp.Rational(fr.numerator, fr.denominator)

def cycle_types_mod(g, bound=2000):
    """Factor degrees of g mod prime ideals above ell=1 mod 4 (i -> +-a)."""
    p = sp.Poly(g, x, extension=sp.I)
    coeffs = p.all_coeffs()
    assert all(c.is_rational for c in coeffs), 'expected rational coeffs'
    from math import gcd
    lcm = 1
    for c in coeffs:
        d = int(sp.denom(c)); lcm = lcm * d // gcd(lcm, d)
    ic = [int(c * lcm) for c in coeffs]  # same roots; degree-drop checked below
    out = []
    for ell in sp.primerange(5, bound):
        if ell % 4 != 1:
            continue
        roots_i = [a for a in range(ell) if (a * a + 1) % ell == 0]
        for a in roots_i:
            # factor over F_ell via sympy GF domain
            fp = sp.Poly([c % ell for c in ic], x, domain=sp.GF(ell))
            if fp.degree() != 4:
                continue
            if sp.gcd(fp, fp.diff()).degree() != 0:
                continue
            fac = sp.factor_list(fp.as_expr(), modulus=ell)[1]
            degs = sorted(sp.Poly(h, x, modulus=ell).degree()
                          for h, e in fac for _ in range(e))
            out.append((ell, a, degs))
    return out

def report(name, g):
    p = sp.Poly(g, x, extension=sp.I)
    assert p.degree() == 4
    fac = sp.factor_list(g, extension=sp.I)[1]
    degs = sorted(sp.Poly(h, x, extension=sp.I).degree() for h, e in fac for _ in range(e))
    sep = sp.gcd(p, p.diff()).degree() == 0
    print(f'{name}: quotient deg=4 separable={sep} factor_degrees_Qi={degs}')
    assert sep and degs == [4], 'transitivity on Omega fails'
    cts = cycle_types_mod(g)
    kinds = {}
    for ell, a, d in cts:
        kinds.setdefault(tuple(d), []).append((ell, a))
    print(f'  mod-ell cycle types ({len(cts)} embeddings): '
          + ', '.join(f'{list(k)} x{len(v)}' for k, v in sorted(kinds.items())))
    if (1, 3) in kinds:
        print(f'  3-cycle example: ell={kinds[(1,3)][0][0]} i->{kinds[(1,3)][0][1]}')
        print('  => A4 <= G_Omega: primitive on Omega=4, |G_O|>=12>8 non-regular')
    else:
        print('  no 3-cycle in range: cycle types are within D4/C4/V4,')
        print('  transitive subgroup of D4 on 4 points is imprimitive (2+2 blocks)')

# 003333: f even degree 8, g(y) = f(sqrt(y))
poly, _ = prev.load('deg7/polys/poly7_003333_w0.gp')
assert all(i == 0 for r, i in poly.values())
assert all(e % 2 == 0 for e in poly), 'expected even'
g003333 = sum(rat(r) * x**(e // 2) for e, (r, i) in poly.items())
report('p=7 003333 Omega4', g003333)

# 221111-8: degree-4 factor h of g(y) from poly_5_1111, f8 = h(x^2)
poly1111, _ = prev.load('polys/poly_5_1111.gp')
deg = max(poly1111)
g = sum(rat(poly1111[2*k][0]) * x**k
        for k in range(deg//2 + 1) if 2*k in poly1111)
hs = [h for h, e in sp.factor_list(g)[1] if sp.Poly(h, x).degree() == 4]
assert len(hs) == 1
report('p=5 221111-8 Omega4', hs[0])
print('OK')

# Exact Galois group of the 003333 quotient quartic over Q (sympy):
# D4 (order 8).  Over Q(i) it is a transitive subgroup (irreducible
# above), hence order 8 or 4 inside D4: imprimitive on Omega=4.
from sympy.polys.numberfields import galois_group
grp, alt = galois_group(sp.Poly(g003333, x), by_name=True)
print(f'p=7 003333 quotient quartic Galois group over Q: {grp} alt={alt}')
assert 'D4' in str(grp)
print('OK2')
