#!/usr/bin/env python3
"""W1/W2 next-step analysis. Criteria fixed in weird2_prereg.md before
the msolve run. Loads existing 8 U (../hstrat-methods/) and new 8 U
(this directory): factor degrees, Newton ell=5,3 (+residuals ell=5),
Frobenius types ell=7,11 and subset-sum intersection, greedy forcing
ell<=100, common <=3-prime forcing set over the 15 non-B U, and the
mod7-class x mod11-class cross table for {7,11}."""
from fractions import Fraction
import itertools
import sympy as sp

s, T = sp.symbols('s T')
OLD = {Fraction(-1): '../hstrat-methods/m3_Um1', Fraction(2): '../hstrat-methods/m3_U2',
       Fraction(3): '../hstrat-methods/m3_U3', Fraction(-2): '../hstrat-methods/m3_Um2',
       Fraction(5): '../hstrat-methods/m3_U5', Fraction(-3): '../hstrat-methods/m3_Um3',
       Fraction(1, 2): '../hstrat-methods/m3_U1_2', Fraction(4): '../hstrat-methods/m3_U4'}
NEW = {Fraction(9): 'm3_U9', Fraction(1, 4): 'm3_U1_4', Fraction(6): 'm3_U6',
       Fraction(7): 'm3_U7', Fraction(8): 'm3_U8', Fraction(10): 'm3_U10',
       Fraction(11): 'm3_U11', Fraction(12): 'm3_U12',
       Fraction(16): 'm3_U16', Fraction(19): 'm3_U19'}
ALL = dict(OLD); ALL.update(NEW)
ORDER = [Fraction(-1), Fraction(2), Fraction(3), Fraction(-2), Fraction(5),
         Fraction(-3), Fraction(1, 2), Fraction(4),
         Fraction(9), Fraction(1, 4), Fraction(6), Fraction(7),
         Fraction(8), Fraction(10), Fraction(11), Fraction(12),
         Fraction(16), Fraction(19)]

def load_factors(U):
    txt = open(ALL[U] + '.ms.out').read()
    poly = sp.sympify(txt[txt.index('[') + 1:txt.rindex(']')].replace('^', '**'))
    fac = sp.factor_list(poly)[1]
    out = [(sp.Poly(f, s), m) for f, m in fac]
    return sorted(out, key=lambda t: -t[0].degree())

def vp(n, ell):
    n = abs(int(n)); v = 0
    while n and n % ell == 0:
        n //= ell; v += 1
    return v

def newton(poly, ell):
    pts = [(i, vp(c, ell)) for i, c in enumerate(poly.all_coeffs()[::-1]) if c != 0]
    hull = []
    for p in pts:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            if (y2 - y1) * (p[0] - x2) >= (p[1] - y2) * (x2 - x1):
                hull.pop()
            else:
                break
        hull.append(p)
    segs = [(x2 - x1, Fraction(y2 - y1, x2 - x1))
            for (x1, y1), (x2, y2) in zip(hull, hull[1:])]
    return hull, segs

def residual(poly, ell, seg):
    (x1, y1), (x2, y2) = seg
    coeffs = poly.all_coeffs()[::-1]
    slope = Fraction(y2 - y1, x2 - x1)
    step = slope.denominator
    terms = {}
    for i in range(x1, x2 + 1):
        y = y1 + slope * (i - x1)
        if y.denominator != 1:
            continue
        c = coeffs[i]
        if c == 0 or vp(c, ell) != int(y):
            continue
        terms[(i - x1) // step] = (int(c) // ell**int(y)) % ell
    expr = sum(a * T**k for k, a in terms.items())
    return slope, sp.Poly(expr, T, modulus=ell)

def primes_upto(n):
    sieve = [True] * (n + 1); out = []
    for i in range(2, n + 1):
        if sieve[i]:
            out.append(i)
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    return out

def factor_degrees_mod(poly_expr, ell):
    p = sp.Poly(poly_expr, s, modulus=ell)
    if sp.gcd(p, p.diff()).degree() > 0:
        return None
    fac = sp.factor_list(poly_expr, modulus=ell)[1]
    degs = []
    for f, m in fac:
        degs += [sp.Poly(f, s).degree()] * m
    return sorted(degs, reverse=True)

def subset_sums(degs):
    sums = {0}
    for d in degs:
        sums |= {v + d for v in list(sums)}
    return sums

def residue(U, ell):
    if U.denominator % ell == 0:
        return None
    return (U.numerator * pow(U.denominator, -1, ell)) % ell

def cls(U, ell):
    r = residue(U, ell)
    if r is None or r == 0:
        return (0,)
    return tuple(sorted({r, pow(r, -1, ell)}))

factors = {U: load_factors(U) for U in ORDER}

print('=== factor degrees ===')
for U in ORDER:
    print('U=%s %s' % (U, [(f.degree(), m) for f, m in factors[U]]))

print()
print('=== W1: Newton ell=5,3 per factor deg>=4; residuals ell=5 ===')
for U in ORDER:
    print('U=%s (mod5=%s)' % (U, residue(U, 5)))
    for f, m in factors[U]:
        if f.degree() < 4:
            continue
        for ell in (5, 3):
            hull, segs = newton(f, ell)
            print('  deg=%d ell=%d segments(len,slope)=%s'
                  % (f.degree(), ell, [(l, str(sl)) for l, sl in segs]))
        hull, segs = newton(f, 5)
        for seg in zip(hull, hull[1:]):
            slope, res = residual(f, 5, seg)
            fac = sp.factor_list(res.as_expr(), modulus=5)[1]
            degs = sorted([(sp.Poly(g, T).degree(), mm) for g, mm in fac],
                          reverse=True)
            print('  deg=%d ell=5 seglen=%d slope=%s residual factor(deg,mult)=%s'
                  % (f.degree(), seg[1][0] - seg[0][0], slope, degs))

print()
print('=== W2: largest factor, type7/type11, intersection, greedy ell<=100 ===')
patterns = {}
for U in ORDER:
    f = factors[U][0][0]; N = f.degree()
    pats = {}
    for ell in primes_upto(100):
        degs = factor_degrees_mod(f.as_expr(), ell)
        if degs is not None and sum(degs) == N:
            pats[ell] = degs
    patterns[U] = pats
    t7, t11 = pats.get(7), pats.get(11)
    inter = None
    if t7 and t11:
        inter = sorted(subset_sums(t7) & subset_sums(t11))
    common = set(range(N + 1)); used = []
    for ell in sorted(pats):
        new = common & subset_sums(pats[ell])
        if new < common:
            used.append(ell); common = new
        if common == {0, N}:
            break
    odd = [ell for ell, d in pats.items() if (N - len(d)) % 2 == 1]
    print('U=%s N=%d mod7=%s mod11=%s type7=%s type11=%s inter=%s '
          'greedy=%s common=%s odd_sign=%d/%d'
          % (U, N, residue(U, 7), residue(U, 11), t7, t11, inter,
             used, sorted(common), len(odd), len(pats)))

print()
print('=== type by residue class (largest factor, N=42 only) ===')
for ell in (7, 11):
    by = {}
    for U in ORDER:
        if factors[U][0][0].degree() != 42:
            continue
        by.setdefault(cls(U, ell), []).append((U, patterns[U].get(ell)))
    for c in sorted(by):
        types = {tuple(t) if t else None for _, t in by[c]}
        print('ell=%d class=%s consistent=%s entries=%s'
              % (ell, c, len(types) == 1, by[c]))

print()
print('=== cross table {7,11}: mod7 class x mod11 class (N=42 types) ===')
def class_type(ell, c):
    for U in ORDER:
        if factors[U][0][0].degree() == 42 and cls(U, ell) == c:
            return patterns[U].get(ell)
    return None
c7 = [(1,), (2, 4), (3, 5), (6,)]
c11 = [(1,), (2, 6), (3, 4), (5, 9), (7, 8), (10,)]
nforce = 0; ntot = 0
for a in c7:
    for b in c11:
        ta, tb = class_type(7, a), class_type(11, b)
        if ta is None or tb is None:
            print('class7=%s class11=%s type missing/ramified (t7=%s t11=%s)'
                  % (a, b, ta, tb))
            continue
        inter = sorted(subset_sums(ta) & subset_sums(tb))
        ntot += 1; nforce += (inter == [0, 42])
        print('class7=%s class11=%s inter=%s forces=%s'
              % (a, b, inter, inter == [0, 42]))
print('forcing combos %d/%d (usable types only)' % (nforce, ntot))

print()
print('=== common forcing set <=3 primes, ell<=100, 15 non-B U (N=42) ===')
generic = [U for U in ORDER if U != Fraction(-1)]
cand = [ell for ell in primes_upto(100)
        if all(ell in patterns[U] for U in generic)]
print('candidate ell usable for all 15:', cand)
found = None
for r in (1, 2, 3):
    for combo in itertools.combinations(cand, r):
        if all(set.intersection(*[subset_sums(patterns[U][ell])
                                  for ell in combo]) == {0, 42}
               for U in generic):
            found = combo; break
    if found:
        break
print('smallest common forcing set:', found)
