#!/usr/bin/env python3
"""Newton polygons + residual polynomials for a big quotient polynomial
(text file, parsed as data) at l=2,3,5,7 over Q(i).

Reading (wild record Lemma A): a segment of length L and slope with
denominator d has residual polynomial of degree L/d over the residue
field. If the residual is separable, its irreducible factors of degree
f_i give primes with e=d, f=f_i; wild orbit size = l-part of d, and
the segment contributes L fixed points if l does not divide d, else 0.
If the residual is not separable, e is a multiple of d (possibly
larger) and only the lower bound on wild orbit size is read here;
factorpadic / Montes next stage is then needed.

Usage: newton_big.py <polyfile> [label]
"""
import sys
from fractions import Fraction
from parse_big import parse_poly, newton, valuation, gdiv

# ---- finite field elements: (a, b) = a + b*I, I^2 = -1, mod p.
# For prime-field residue (split l=5, l=2) b is always 0 and the
# embedding of i is folded in before reduction.
def fadd(x, y, p): return ((x[0] + y[0]) % p, (x[1] + y[1]) % p)
def fsub(x, y, p): return ((x[0] - y[0]) % p, (x[1] - y[1]) % p)
def fmul(x, y, p):
    return ((x[0] * y[0] - x[1] * y[1]) % p,
            (x[0] * y[1] + x[1] * y[0]) % p)
def finv(x, p):
    n = (x[0] * x[0] + x[1] * x[1]) % p
    ni = pow(n, -1, p)
    return (x[0] * ni % p, -x[1] * ni % p)
ZERO, ONE = (0, 0), (1, 0)

def ptr(poly):
    poly = list(poly)
    while poly and poly[-1] == ZERO:
        poly.pop()
    return poly

def pmod(a, b, p):
    a = ptr(a)
    if len(a) < len(b):
        return a
    binv = finv(b[-1], p)
    while len(a) >= len(b) and a:
        k = len(a) - len(b)
        c = fmul(a[-1], binv, p)
        for j in range(len(b)):
            a[k + j] = fsub(a[k + j], fmul(c, b[j], p), p)
        a = ptr(a)
    return a

def pmulmod(a, b, mod, p):
    if not a or not b:
        return []
    out = [ZERO] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == ZERO:
            continue
        for j, y in enumerate(b):
            if y != ZERO:
                out[i + j] = fadd(out[i + j], fmul(x, y, p), p)
    return pmod(out, mod, p)

def ppowmod(a, e, mod, p):
    r = [ONE]
    while e:
        if e & 1:
            r = pmulmod(r, a, mod, p)
        a = pmulmod(a, a, mod, p)
        e >>= 1
    return r

def pgcd(a, b, p):
    a, b = ptr(a), ptr(b)
    while b:
        a, b = b, pmod(a, b, p)
    if a:
        inv = finv(a[-1], p)
        a = [fmul(c, inv, p) for c in a]
    return a

def pderiv(a, p):
    return ptr([((i % p) * a[i][0] % p, (i % p) * a[i][1] % p)
                for i in range(1, len(a))])

def factor_degrees(res, p, q):
    """Distinct-degree factorization of squarefree part.
    Returns (separable, [(factor_degree, count), ...] or None)."""
    res = ptr(res)
    if len(res) <= 1:
        return True, []
    g = pgcd(res, pderiv(res, p), p)
    separable = len(g) <= 1
    # squarefree part
    sq = res
    if not separable:
        # exact division res / g
        sq = pdiv_exact(res, g, p)
    out, rem, h, d = [], sq, [ZERO, ONE], 1
    while len(rem) - 1 >= 2 * d:
        h = ppowmod(h, q, rem, p)  # h = x^(q^d) mod rem
        gg = pgcd(rem, psub(h, [ZERO, ONE], p), p)
        if len(gg) > 1:
            out.append((d, (len(gg) - 1) // d))
            rem = pdiv_exact(rem, gg, p)
            h = pmod(h, rem, p) if len(rem) > 1 else h
        d += 1
    if len(rem) > 1:
        out.append((len(rem) - 1, 1))
    return separable, out

def psub(a, b, p):
    n = max(len(a), len(b))
    return ptr([fsub(a[i] if i < len(a) else ZERO,
                      b[i] if i < len(b) else ZERO, p) for i in range(n)])

def pdiv_exact(a, b, p):
    a = ptr(a)
    q = [ZERO] * max(0, len(a) - len(b) + 1)
    binv = finv(b[-1], p)
    while len(a) >= len(b) and a:
        k = len(a) - len(b)
        c = fmul(a[-1], binv, p)
        q[k] = c
        for j in range(len(b)):
            a[k + j] = fsub(a[k + j], fmul(c, b[j], p), p)
        a = ptr(a)
    assert not a, 'not exact division'
    return ptr(q)

# ---- residual coefficients
def unit_part(c, l, prime):
    """c / pi^v reduced in residue field. prime=(a,b) gaussian prime;
    for inert l, prime=(l,0) and residue is F_{l^2}; split l=5 and
    l=2 residue is prime field (returned as (value,0))."""
    if l == 2:
        return (1, 0)  # residue field F2: every unit is 1
    v = valuation(c, l, prime if prime[1] != 0 else None)
    assert v.denominator == 1, (c, l, v)
    re_, im = c
    if prime[1] == 0:
        # inert: c / l^v has re, im with denominators prime to l
        re_, im = re_ / Fraction(l) ** int(v), im / Fraction(l) ** int(v)
        assert re_.denominator % l != 0 and im.denominator % l != 0
        a = (re_.numerator % l) * pow(re_.denominator % l, -1, l) % l
        b = (im.numerator % l) * pow(im.denominator % l, -1, l) % l
        return (a, b)                  # F_{l^2}
    # split prime pi: c = A/B, A gaussian integer, B positive integer.
    # c = pi^v * A1 / (conj(pi)^s * B1), s = v_l(B), B1 prime to l,
    # A1 = A / pi^(v+s) not divisible by pi. Evaluate i -> s0 mod pi.
    from math import gcd
    from parse_big import vp_int
    den = re_.denominator * im.denominator // gcd(
        re_.denominator, im.denominator)
    A = (int(re_ * den), int(im * den))
    s = vp_int(den, l)
    B1 = den // l ** s
    A1 = A
    for _ in range(int(v) + s):
        A1 = gdiv(A1, prime)
        assert A1 is not None
    s0 = 2 if prime == (2, -1) else -2   # i mod pi
    num = (A1[0] + A1[1] * s0) % l
    conj_eval = (prime[0] - prime[1] * s0) % l  # conj(pi) mod pi, != 0
    assert conj_eval % l != 0 and num % l != 0
    return (num * pow(conj_eval, -s, l) % l
            * pow(B1 % l, -1, l) % l, 0)

def segment_residual(coeffs, l, prime, seg):
    length, slope, x1, y1 = seg
    d = slope.denominator
    assert length % d == 0
    res = []
    for j in range(length // d + 1):
        i = x1 + j * d
        c = coeffs[i]
        v = valuation(c, l, prime if l != 2 else None)
        if v is None or v > y1 + j * d * slope:
            res.append(ZERO)
        else:
            assert v == y1 + j * d * slope
            res.append(unit_part(c, l, prime))
    return res, d

def lpart(n, l):
    w = 1
    while n % l == 0:
        n //= l
        w *= l
    return w

def analyze(coeffs, label):
    n = len(coeffs) - 1
    print(f'== {label} deg={n} lead={coeffs[-1]} '
          f'gaussian={any(c[1] != 0 for c in coeffs)}')
    cases = [(2, (1, 1), 2), (3, (3, 0), 9), (5, (2, -1), 5),
             (5, (2, 1), 5), (7, (7, 0), 49)]
    for l, prime, q in cases:
        segs = newton(coeffs, l, prime if l in (5,) else None)
        print(f' l={l} prime={prime} segments='
              f'{[(ln, str(sl)) for ln, sl, _, _ in segs]}')
        fix_known, fix_unknown, min_wild = 0, 0, None
        for seg in segs:
            res, d = segment_residual(coeffs, l, prime, seg)
            sep, fac = factor_degrees(res, l, q)
            w = lpart(d, l)
            print(f'   seg len={seg[0]} slope={seg[1]} d={d} '
                  f'residual_deg={len(res)-1} separable={sep} '
                  f'factor_degrees={fac} wild_orbit>={w}')
            if sep:
                if w == 1:
                    fix_known += seg[0]
                elif min_wild is None or w < min_wild:
                    min_wild = w
            else:
                fix_unknown += seg[0]
                if w > 1 and (min_wild is None or w < min_wild):
                    min_wild = w
        print(f'   -> Fix(W) known>={fix_known}, undecided points='
              f'{fix_unknown}, min nontrivial wild orbit '
              f'{"=" if fix_unknown == 0 else ">="} {min_wild}')

if __name__ == '__main__':
    coeffs = parse_poly(open(sys.argv[1]).read())
    analyze(coeffs, sys.argv[2] if len(sys.argv) > 2 else sys.argv[1])
