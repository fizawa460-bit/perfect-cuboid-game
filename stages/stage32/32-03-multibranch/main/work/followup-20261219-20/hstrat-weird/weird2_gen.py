#!/usr/bin/env python3
"""W1/W2 next step: generate msolve inputs for new U values.
Equations identical to ../hstrat-methods/gen_m3.py (same foot system,
critical values {+-1, +-sqrt(U)}). Control: regenerating U=2 and U=4
must reproduce the existing m3_U2.ms / m3_U4.ms byte for byte.
New U: 9, 1/4 (squares), 6,7,8,10 (record's list), 11,12
(mod 11 classes {0},{1} completion). See weird2_prereg.md."""
import sympy as sp
from fractions import Fraction

a1, a0, b1, b0, w, s = sp.symbols('a1 a0 b1 b0 w s')
eqs_text = open('../hstrat-q21/eqs.txt').read().strip().splitlines()
E1, E2, E3, E0 = [sp.sympify(t.replace('^', '**')) for t in eqs_text]
S = a0**2 - a0*a1*b1 - 2*a0*b0 + a0*b1**2 + a1**2*b0 - a1*b0*b1 + b0**2
Deg = sp.expand(a0*b0*S*(a1**2-4*a0)*(b1**2-4*b0))
assert sp.expand(a0**3*(4*a0-a1**2)**2 + b0*(4*b0-b1**2)**2 - E0) == 0

def render(U):
    eqs = [E1,
           sp.expand(E2 - 16*(1+U)*b0*(4*b0-b1**2)**2),
           E3,
           sp.expand(a0**3*(4*a0-a1**2)**2 - U*b0*(4*b0-b1**2)**2),
           s*a0 - b0,
           w*Deg - 1]
    eqs = [sp.expand(e * U.denominator) if i in (1, 3) else e
           for i, e in enumerate(eqs)]
    return ('a1,a0,b1,b0,w,s\n0\n'
            + ',\n'.join(str(e).replace('**', '^') for e in eqs) + '\n')

# control: byte-identical regeneration of existing inputs
for U, old in [(Fraction(2), '../hstrat-methods/m3_U2.ms'),
               (Fraction(4), '../hstrat-methods/m3_U4.ms')]:
    assert render(U) == open(old).read(), ('control mismatch', U)
    print('control U=%s reproduces %s' % (U, old))

for U in [Fraction(9), Fraction(1, 4), Fraction(6), Fraction(7),
          Fraction(8), Fraction(10), Fraction(11), Fraction(12)]:
    name = 'm3_U%s.ms' % str(U).replace('-', 'm').replace('/', '_')
    with open(name, 'w') as f:
        f.write(render(U))
    print(name, 'U=', U)
