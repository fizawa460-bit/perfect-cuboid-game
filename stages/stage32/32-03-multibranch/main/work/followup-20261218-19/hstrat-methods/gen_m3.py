#!/usr/bin/env python3
"""M3: specialization sweep. Critical values {1,-1,sqrt(U),-sqrt(U)};
U=-1 is B={0,inf,+-1,+-i} control (Q21 system). For other rational U,
same foot system with H(t) proportional to (t^2-1)(t^2-U).
Equations derived from resultant coefficients (see trial note):
 E1=0, E3=0 (unchanged),
 E2 - 16(1+U) b0 (4b0-b1^2)^2 = 0,
 a0^3 (4a0-a1^2)^2 - U b0 (4b0-b1^2)^2 = 0,
 s*a0-b0=0 (s=r=b0/a0), saturation w*Deg-1=0.
Deg = a0*b0*S*(a1^2-4a0)*(b1^2-4b0), S=resultant form.
Gate (pre-registered): factor degrees of elimination polynomial in s over Q.
Control U=-1 must give [1^7,4,16,21]. Method alive if generic U pattern
differs from control in a stable way (B exceptional) or is uniformly
irreducible-shaped (family-level transitivity); dead if pattern is
uninterpretable (block merging/splitting cannot be separated) or
case-by-case with no stable distinction.
"""
import sympy as sp
from fractions import Fraction

a1, a0, b1, b0, w, s = sp.symbols('a1 a0 b1 b0 w s')
eqs_text = open('../hstrat-q21/eqs.txt').read().strip().splitlines()
E1, E2, E3, E0 = [sp.sympify(t.replace('^', '**')) for t in eqs_text]
S = a0**2 - a0*a1*b1 - 2*a0*b0 + a0*b1**2 + a1**2*b0 - a1*b0*b1 + b0**2
Deg = sp.expand(a0*b0*S*(a1**2-4*a0)*(b1**2-4*b0))
# check U=-1 reproduces E0 up to scale
assert sp.expand(a0**3*(4*a0-a1**2)**2 + b0*(4*b0-b1**2)**2 - E0) == 0

for U in [Fraction(-1), Fraction(2), Fraction(3), Fraction(-2), Fraction(5), Fraction(1, 2)]:
    eqs = [E1,
           sp.expand(E2 - 16*(1+U)*b0*(4*b0-b1**2)**2),
           E3,
           sp.expand(a0**3*(4*a0-a1**2)**2 - U*b0*(4*b0-b1**2)**2),
           s*a0 - b0,
           w*Deg - 1]
    # clear denominators
    eqs = [sp.expand(e * U.denominator) if i in (1, 3) else e
           for i, e in enumerate(eqs)]
    name = 'm3_U%s.ms' % str(U).replace('-', 'm').replace('/', '_')
    with open(name, 'w') as f:
        f.write('a1,a0,b1,b0,w,s\n0\n')
        f.write(',\n'.join(str(e).replace('**', '^') for e in eqs) + '\n')
    print(name, 'U=', U)
