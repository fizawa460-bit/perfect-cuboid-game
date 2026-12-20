#!/usr/bin/env python3
"""W3 premise check on known blocks (2026-12-19).

Reuses existing polynomials only:
- Q21 f21 coefficients: hstrat-q21-determination-20261218.md (via m1_ablation.py text)
- Q28 quot28.gp: hstrat-q28/ (text read)
- p=5 layer polys and p=7 orbit48 poly: repo origin/main adba34e0e route-E, git show read-only

Criterion (fixed before counting): G_K (K=Q(i)) transitive on Omega
(polynomial irreducible over Q(i)) and G_K contains an element whose
Omega cycle type has a prime cycle length r with |Omega|/2 < r <= |Omega|-3.
Raising to the lcm of the other cycle lengths (coprime to r) isolates an
r-cycle; Jordan's theorem then gives G_Omega >= A_|Omega|, hence primitive,
and |G_O| >= |Omega|!/2 > |O| in the cases below, hence G_O non-regular.
For ell = 1 mod 4 the Frobenius element at a prime above ell lies in G_K
directly; for Q28 ell=43 = 3 mod 4 we use its square (in G_K), whose
cycle type is computed from the mod-43 factor degrees.
Factor degrees mod ell = Frobenius cycle type requires ell not dividing
the polynomial discriminant; checked via separability mod ell + degree kept.
"""
import subprocess
import sympy as sp
from math import factorial

x = sp.symbols('x')
NOTES = '/home/hatch/workspace/goals/stage32-03-middle-verification/agent_notes'
REPO = '/home/hatch/workspace/stage32-work'
R = 'stages/stage32/32-03-multibranch/MB104/route-E/'

def get(path):
    return subprocess.check_output(['git', '-C', REPO, 'show', 'origin/main:' + R + path], text=True)

# --- existing polynomials ---
txt = open(NOTES + '/hstrat-methods/m1_ablation.py').read()
coeffs = eval(txt.split('f21_coeffs = ')[1].split(']\n')[0] + ']')
f21 = sum(c * x**(21 - i) for i, c in enumerate(coeffs))
f28 = sp.sympify(open(NOTES + '/hstrat-q28/quot28.gp').read().replace('^', '**'))
p48 = sp.sympify(get('e50/orb48/red.log').splitlines()[2].replace('^', '**'))
p0211 = sp.sympify(get('e48/polys/poly_5_0211.gp').replace('^', '**'))
fac0211 = {sp.Poly(f, x).degree(): f for f, e in sp.factor_list(p0211)[1]}
f32, f8 = fac0211[32], fac0211[8]

def factor_degrees_Qi(poly):
    return sorted(sp.Poly(f, x, extension=sp.I).degree()
                  for f, e in sp.factor_list(poly, extension=sp.I)[1] for _ in range(e))

def factor_degrees_mod(poly, ell):
    p = sp.Poly(poly, x, modulus=ell)
    assert p.degree() == sp.Poly(poly, x).degree(), 'degree dropped mod ell'
    assert sp.gcd(p, p.diff()).degree() == 0, 'not separable mod ell'
    fac = sp.factor_list(poly, modulus=ell)[1]
    return sorted((sp.Poly(f, x).degree() for f, m in fac for _ in range(m)), reverse=True)

def square_cycle_type(degs):
    out = []
    for d in degs:
        if d % 2 == 1:
            out.append(d)
        else:
            out += [d // 2, d // 2]
    return sorted(out, reverse=True)

# name, poly, |O|, |Omega|, d, ell, expected mod-ell degrees, prime cycle r on Omega
cases = [
    ('p5 222011 block8 (Omega8)', f8, 8, 8, 1, 17, [5, 3], 5),
    ('p5 Q16 (O32 -> Omega16)', f32, 32, 16, 2, 97, [11, 11, 8, 1, 1], 11),
    ('p5 Q21 (O168 -> Omega21)', f21, 168, 21, 8, 89, [13, 8], 13),
    ('p7 Q28 (O56 -> Omega28)', f28, 56, 28, 2, 43, [23, 3, 2], 23),
    ('p7 022233 block48 (Omega48)', p48, 48, 48, 1, 97, [29, 16, 3], 29),
]
for name, poly, O, Om, d, ell, expected, r in cases:
    qi = factor_degrees_Qi(poly)
    degs = factor_degrees_mod(poly, ell)
    assert degs == expected, (name, degs)
    assert sp.isprime(r) and Om / 2 < r <= Om - 3
    print(f'{name}: deg={sp.Poly(poly, x).degree()} factor-degrees over Q(i)={qi} '
          f'ell={ell} (mod4={ell % 4}) factor-degrees mod ell={degs} r={r} '
          f'|Omega|!/2 > |O|: {factorial(Om)//2} > {O} = {factorial(Om)//2 > O}')
    if name.startswith('p7 Q28'):
        print(f'   ell=3 mod4: Frobenius square (in G_K) cycle type={square_cycle_type(degs)}')
    if name.startswith('p5 Q16'):
        print('   two 11-cycles on O32 are swapped by iota (fixed-point-free involution '
              'commuting with G_K cannot preserve an 11-cycle support), '
              'giving an 11-cycle on Omega16')

# p=11 12-layer: |O|=12, d=2, |Omega|=6, |G_O|=24 (record, unaudited PC numeric).
# Image H of G_O in Sym(Omega) is transitive, |H| divides 24 and is a multiple of 6.
# Point stabiliser orders 1,2,4 are each properly contained in a Sylow-2 subgroup
# (orders 2,4,8 resp. when |H|=6,12,24; for |H|=6 stabiliser 1 < subgroup of order 2),
# so the stabiliser is never maximal: action is imprimitive.
print('p11 12-layer: |Omega|=6, |G_O|=24 => image order in {6,12,24}, '
      'point stabiliser order in {1,2,4}, never maximal => Omega action imprimitive')
print('counting: confirmed 9 (above 5 + p7 168x4 from record, unaudited), '
      'premise counterexample 1 (p11), undecidable 9, total 19')
