#!/usr/bin/env python3
"""Weird combos (data side), 2026-12-19. Cloud only, existing M3 outputs.

W1  specialization sweep (U) x quotient inertia / valuation classes:
    M3 measured only Q-factor degrees along U. Here: Newton polygons at
    ell=2,3,5 of each Q-factor (largest/middle/small) for the 8 U values.
    Segment length = #roots with that valuation; an inertia orbit lies
    inside a valuation class, so segment length is an UPPER bound for an
    inertia orbit in that class, not e itself (B: segment 12 = e_Q=12
    was settled separately by discriminant parity).
    Pre-registered gate:
      control U=-1: degrees [21,16,4,1^7]; 21-factor Newton at 5 has
        vertices (0,0),(9,0),(21,20) (q21 determination record).
      alive (diagnostic): largest-factor segment pattern at ell=5 stable
        across non-square U (allowing U divisible by 5 as special) and
        roughly double the B pattern; dead: pattern varies case by case
        with no stable shape, or max segment <= half generically
        (H04 shape not family-stable even as valuation class).

W2  specialization sweep (U) x Frobenius cycle type / subset-sum forcing:
    M1 measured Frobenius forcing only at B (Q21/Q28), case-specific.
    Here: mod-ell factor degrees of the largest factor (42 generic,
    21 at B) for primes ell<=100, all 8 U.
    Pre-registered gate:
      control U=-1: ell=17 gives [21] (M1 record).
      alive (diagnostic): a single ell<=100 irreducible for >=4 of the 6
        non-square generic U, or a common set of <=3 primes whose subset
        sums force {0,42} for all 6; dead: forcing primes scattered /
        absent <=100 for some U (M1 case-specificity extends to family).
"""
import glob
from fractions import Fraction
from math import gcd
import sympy as sp

s = sp.symbols('s')
FILES = {Fraction(-1): 'm3_Um1', Fraction(2): 'm3_U2', Fraction(3): 'm3_U3',
         Fraction(-2): 'm3_Um2', Fraction(5): 'm3_U5', Fraction(-3): 'm3_Um3',
         Fraction(1, 2): 'm3_U1_2', Fraction(4): 'm3_U4'}
BASE = '../hstrat-methods/'

def load_factors(U):
    txt = open(BASE + FILES[U] + '.ms.out').read()
    poly = sp.sympify(txt[txt.index('[') + 1:txt.rindex(']')].replace('^', '**'))
    fac = sp.factor_list(poly)[1]
    out = []
    for f, m in fac:
        out += [(sp.Poly(f, s), m)]
    return sorted(out, key=lambda t: -t[0].degree())

def vp(n, ell):
    n = abs(int(n)); v = 0
    while n and n % ell == 0:
        n //= ell; v += 1
    return v

def newton(poly, ell):
    # points (i, v_ell(c_i)), lower convex hull, return segments
    pts = [(i, vp(c, ell)) for i, c in enumerate(poly.all_coeffs()[::-1]) if c != 0]
    hull = []
    for p in pts:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            # keep p if it makes a clockwise (lower hull) turn
            if (y2 - y1) * (p[0] - x2) >= (p[1] - y2) * (x2 - x1):
                hull.pop()
            else:
                break
        hull.append(p)
    segs = []
    for (x1, y1), (x2, y2) in zip(hull, hull[1:]):
        segs.append((x2 - x1, Fraction(y2 - y1, x2 - x1)))
    return hull, segs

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
        return None  # ramified / repeated: Frobenius cycle type undefined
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

all_factors = {}
print('=== W1: U x Newton (ell=2,3,5), per Q-factor ===')
for U in [Fraction(-1), Fraction(2), Fraction(3), Fraction(-2),
          Fraction(5), Fraction(-3), Fraction(1, 2), Fraction(4)]:
    facs = load_factors(U)
    all_factors[U] = facs
    print('U=%s factor degrees %s' % (U, [(f.degree(), m) for f, m in facs]))
    for f, m in facs:
        if f.degree() < 4:
            continue
        for ell in (2, 3, 5):
            hull, segs = newton(f, ell)
            print('  deg=%d mult=%d ell=%d hull=%s segments(len,slope)=%s'
                  % (f.degree(), m, ell, hull,
                     [(l, str(sl)) for l, sl in segs]))

print()
print('=== W2: U x Frobenius factor degrees of largest factor, ell<=100 ===')
generic = [Fraction(2), Fraction(3), Fraction(-2), Fraction(5),
           Fraction(-3), Fraction(1, 2)]
patterns = {}   # U -> {ell: degs}
for U in [Fraction(-1)] + generic + [Fraction(4)]:
    f = all_factors[U][0][0]
    N = f.degree()
    pats = {}
    for ell in primes_upto(100):
        degs = factor_degrees_mod(f.as_expr(), ell)
        if degs is not None and sum(degs) == N:
            pats[ell] = degs
    patterns[U] = pats
    irred = [ell for ell, d in pats.items() if d == [N]]
    # greedy forcing in increasing ell
    common = set(range(N + 1)); used = []
    for ell in sorted(pats):
        new = common & subset_sums(pats[ell])
        if new < common:
            used.append(ell); common = new
        if common == {0, N}:
            break
    print('U=%s N=%d usable_ell=%d irreducible_ell=%s greedy_forcing=%s common=%s'
          % (U, N, len(pats), irred, used, sorted(common)))
    # sign parity summary: sign = (-1)^(N-#factors)
    odd = [ell for ell, d in pats.items() if (N - len(d)) % 2 == 1]
    print('   odd-sign Frobenius ell count %d/%d' % (len(odd), len(pats)))

# common forcing set search (<=3 primes, ell<=100) for the 6 generic U
print()
print('common forcing set (<=3 primes) for 6 generic U:')
import itertools
cand = [ell for ell in primes_upto(100)
        if all(ell in patterns[U] for U in generic)]
found = None
for r in (1, 2, 3):
    for combo in itertools.combinations(cand, r):
        ok = True
        for U in generic:
            common = set(range(43))
            for ell in combo:
                common &= subset_sums(patterns[U][ell])
            if common != {0, 42}:
                ok = False; break
        if ok:
            found = combo; break
    if found:
        break
print('  candidate ell usable for all 6:', cand)
print('  smallest common forcing set:', found)
# per-ell irreducibility count across generic U
for ell in primes_upto(100):
    cnt = sum(1 for U in generic if patterns[U].get(ell) == [42])
    if cnt:
        print('  ell=%d irreducible for %d/6 generic U' % (ell, cnt))
