#!/usr/bin/env python3
"""Factor discriminants of Q21/Q28 quotient polynomials (candidate ramified
primes for a second inertia prime). Own code, polynomials read as text.
Runtime about 1 minute (discriminants are large)."""
import sympy as sp
from pathlib import Path
src = open(Path(__file__).with_name('scan_newton.py')).read().split("for name, coeff")[0]
src = src.replace("Path(__file__).parent.parent", "Path('.').resolve().parent")
exec(src)
x = sp.symbols('x')
for name, coeff in [('Q21', coeff21), ('Q28', coeff28)]:
    f = sum(c * x**i for i, c in enumerate(coeff))
    d = sp.discriminant(f, x)
    print(name, 'disc digits', len(str(abs(int(d)))))
    fac = sp.factorint(int(d), limit=100000)
    # print small factors fully; huge squared prime abbreviated by digit count
    small = {p: e for p, e in fac.items() if abs(p) < 10**7}
    big = [(len(str(abs(p))), e) for p, e in fac.items() if abs(p) >= 10**7]
    print(name, 'small prime factors (p: exponent):', small)
    print(name, 'large factors (digits, exponent):', big)
