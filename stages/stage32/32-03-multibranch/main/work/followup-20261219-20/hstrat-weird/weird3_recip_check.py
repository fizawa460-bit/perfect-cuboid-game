#!/usr/bin/env python3
"""U=-1/3 discriminant check (2026-12-19).

Finding: the s-elimination polynomial is identical for reciprocal pairs
already computed: f_2 == f_{1/2} and f_4 == f_{1/4} exactly (degree 89,
all factors). Hence f_{-1/3} is predicted to equal f_{-3}, whose
42-factor discriminant is a square (gp issquare=1, see
weird2-disc-existing.txt). Direct elimination at U=-1/3 in cloud sympy
(lex Groebner) did not finish in ~12 min; msolve on home PC is ~66 s
per value (previous measured) and was not run here (no PC approval in
this task). Numeric spot check: solutions of the foot system at
U=-1/3 (nsolve, random starts) give s=b0/a0 values satisfying
f_{-3}(s)=0 to relative error ~1e-17.
"""
import random
import sympy as sp

s, a1, a0, b1, b0 = sp.symbols('s a1 a0 b1 b0')
BASE = '/home/hatch/workspace/goals/stage32-03-middle-verification/agent_notes/'


def load_poly(path):
    txt = open(BASE + path).read()
    return sp.Poly(sp.sympify(txt[txt.index('[') + 1:txt.rindex(']')]
                              .replace('^', '**')), s)


for a, b in [('hstrat-methods/m3_U2.ms.out', 'hstrat-methods/m3_U1_2.ms.out'),
             ('hstrat-methods/m3_U4.ms.out', 'hstrat-weird/m3_U1_4.ms.out')]:
    pa, pb = load_poly(a), load_poly(b)
    print(a, b, 'deg', pa.degree(), pb.degree(), 'identical:', pa == pb)

# numeric spot check at U=-1/3 against f_{-3}
E1, E2, E3, E0 = [sp.sympify(t.replace('^', '**')) for t in
                   open(BASE + 'hstrat-q21/eqs.txt').read().strip().splitlines()]
U = sp.Rational(-1, 3)
eqs = [E1, sp.expand(E2 - 16 * (1 + U) * b0 * (4 * b0 - b1**2)**2), E3,
       sp.expand(a0**3 * (4 * a0 - a1**2)**2 - U * b0 * (4 * b0 - b1**2)**2)]
S = a0**2 - a0*a1*b1 - 2*a0*b0 + a0*b1**2 + a1**2*b0 - a1*b0*b1 + b0**2
Deg = a0 * b0 * S * (a1**2 - 4*a0) * (b1**2 - 4*b0)
f = load_poly('hstrat-methods/m3_Um3.ms.out')
random.seed(1)
found = []
for _ in range(60):
    guess = [complex(random.uniform(-2, 2), random.uniform(-2, 2))
             for _ in range(4)]
    try:
        sol = sp.nsolve(eqs, [a1, a0, b1, b0], guess,
                        tol=1e-14, maxsteps=200, prec=30)
    except Exception:
        continue
    vals = [complex(sol[i]) for i in range(4)]
    sub = dict(zip([a1, a0, b1, b0], vals))
    if max(abs(complex(e.subs(sub))) for e in eqs) > 1e-8:
        continue
    if abs(complex(Deg.subs(sub))) < 1e-6:
        continue
    sv = vals[3] / vals[1]
    if any(abs(sv - t) < 1e-6 for t in found):
        continue
    scale = sum(abs(complex(c)) * abs(sv)**k
                for k, c in enumerate(f.all_coeffs()[::-1]))
    found.append(sv)
    print('s =', sv, '|f_{-3}(s)|/scale =', abs(complex(f.eval(sv))) / scale)
print('distinct s found:', len(found))
