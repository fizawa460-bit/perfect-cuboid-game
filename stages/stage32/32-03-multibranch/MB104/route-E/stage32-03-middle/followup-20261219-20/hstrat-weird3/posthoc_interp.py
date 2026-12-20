#!/usr/bin/env python3
"""POST-HOC exploratory (not a gate): after G3 death, which coefficients of
the monic 42-factor are low-degree polynomials in U (mod 1000003)?
- poly11 train12/test5 match per coefficient index (recompute of G3 detail)
- leave-one-out degree<=15 interpolation over 16 of 17 generic U values:
  pass for a coefficient => consistent with U-degree <=15 (mod ell).
This estimates how many U values interpolation recovery would need.
It does not revive G3 and makes no prediction for U=-1/3.
"""
import json, os
from fractions import Fraction
import sympy as sp

s = sp.symbols('s')
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
FILES = {
    Fraction(2): 'hstrat-methods/m3_U2', Fraction(3): 'hstrat-methods/m3_U3',
    Fraction(-2): 'hstrat-methods/m3_Um2', Fraction(5): 'hstrat-methods/m3_U5',
    Fraction(-3): 'hstrat-methods/m3_Um3', Fraction(1, 2): 'hstrat-methods/m3_U1_2',
    Fraction(4): 'hstrat-methods/m3_U4', Fraction(9): 'hstrat-weird/m3_U9',
    Fraction(1, 4): 'hstrat-weird/m3_U1_4', Fraction(6): 'hstrat-weird/m3_U6',
    Fraction(7): 'hstrat-weird/m3_U7', Fraction(8): 'hstrat-weird/m3_U8',
    Fraction(10): 'hstrat-weird/m3_U10', Fraction(11): 'hstrat-weird/m3_U11',
    Fraction(12): 'hstrat-weird/m3_U12', Fraction(16): 'hstrat-weird/m3_U16',
    Fraction(19): 'hstrat-weird/m3_U19',
}
ELL = 1000003
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'coeffs_mod.json')

def coeff_vector(U):
    txt = open(os.path.join(BASE, FILES[U] + '.ms.out')).read()
    poly = sp.sympify(txt[txt.index('[') + 1:txt.rindex(']')].replace('^', '**'))
    fac = sp.factor_list(poly)[1]
    polys = [sp.Poly(f, s) for f, m in fac for _ in range(m)]
    p = max(polys, key=lambda q: q.degree())
    assert p.degree() == 42
    lc = sp.Rational(p.LC())
    out = []
    for c in p.all_coeffs():
        q = sp.Rational(c) / lc
        assert q.q % ELL != 0
        out.append((int(q.p) % ELL) * pow(int(q.q) % ELL, -1, ELL) % ELL)
    return out

if os.path.exists(CACHE):
    raw = json.load(open(CACHE))
    data = {Fraction(k): v for k, v in raw.items()}
else:
    data = {U: coeff_vector(U) for U in FILES}
    json.dump({str(k): v for k, v in data.items()}, open(CACHE, 'w'))

def mod_frac(fr):
    return (fr.numerator % ELL) * pow(fr.denominator % ELL, -1, ELL) % ELL

def lagrange(xs, ys, x):
    total = 0
    for i in range(len(xs)):
        num = den = 1
        for j in range(len(xs)):
            if j != i:
                num = num * (x - xs[j]) % ELL
                den = den * (xs[i] - xs[j]) % ELL
        total = (total + ys[i] * num % ELL * pow(den, -1, ELL)) % ELL
    return total

train = [Fraction(u) for u in [2, 3, -2, 5, -3, Fraction(1, 2), 4, 6, 7, 8, 9, 10]]
test = [Fraction(u) for u in [11, 12, 16, 19, Fraction(1, 4)]]
print('poly11 per-coefficient test matches (of 5):')
row = []
for ci in range(43):
    ys = [data[u][ci] for u in train]
    m = sum(1 for u in test
            if lagrange([mod_frac(u) for u in train], ys, mod_frac(u)) == data[u][ci])
    row.append(m)
print(row)
print('coeff indices matching all 5:', [i for i, m in enumerate(row) if m == 5])

generic = list(FILES)
print('leave-one-out degree<=15 (16 train -> 1 held out), per coefficient passes (of 17):')
row2 = []
for ci in range(43):
    ok = 0
    for held in generic:
        tr = [u for u in generic if u != held]
        pred = lagrange([mod_frac(u) for u in tr], [data[u][ci] for u in tr],
                        mod_frac(held))
        ok += (pred == data[held][ci])
    row2.append(ok)
print(row2)
print('coeff indices LOO all-pass:', [i for i, m in enumerate(row2) if m == 17])
