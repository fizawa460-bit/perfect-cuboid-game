#!/usr/bin/env python3
"""Generate a gp factorpadic script (integer coefficients only, made by
us) from a quotient polynomial text file.

Modes:
  l5  : one prime above 5 only (pi=(2+i) by default; --pi 2-i for the
        other). Embed i -> sqrt(-1) in Q_5, scale x=y/5^k to monic
        5-integral, reduce coefficients mod 5^prec. Factor degrees are
        e*f over Q(i)_pi. One prime suffices for Lemma B (any single
        inertia group); Newton first (newton_big.py) tells which prime
        has the finer polygon.
  norm: l=2 or 3, gaussian poly: norm poly f*fbar (degree 2N) over Q,
        factorpadic over Q_l; factor degree = 2*e_rel*f_rel.
        Rational poly: direct f over Q_l; factor degree = e_Q*f_Q
        (odd l: e_rel=e_Q since Q(i)/Q unramified; l=2: e_rel=e_Q/2).
Precision ladder: give prec list, e.g. 160,320,640. Stability across
the ladder is a gate, not a proof (wild2 record §5).

Usage:
  make_factorpadic_big.py l5 <polyfile> <label> 160,320,640 [--pi 2-i]
  make_factorpadic_big.py norm <polyfile> <label> <l> 160,320
Output: gp script on stdout. Run on home PC: gp -q < script.gp
"""
import sys
from fractions import Fraction
from math import gcd, ceil
from parse_big import parse_poly, newton, valuation, vp_frac, gdiv


def sqrt_minus1_mod5prec(prec, sign):
    s, mod = sign * 2, 5
    while mod < 5 ** prec:
        mod2 = mod * mod
        s = (s - (s * s + 1) * pow(2 * s, -1, mod2)) % mod2
        mod = mod2
    return s % (5 ** prec)


def coeff_mod5(c, pi, s, prec):
    mod = 5 ** prec
    re_, im = c
    den = re_.denominator * im.denominator // gcd(
        re_.denominator, im.denominator)
    num, den_g = (int(re_ * den), int(im * den)), (den, 0)
    while True:
        q = gdiv(den_g, pi)
        if q is None:
            break
        den_g, num = q, gdiv(num, pi)
        assert num is not None
    ev = lambda z: (z[0] + z[1] * s) % mod
    d = ev(den_g)
    assert d % 5 != 0
    return ev(num) * pow(d, -1, mod) % mod


def gen_l5(coeffs, label, precs, pi):
    # normalize to monic (roots unchanged); 112233 omega756 lead != 1
    la, lb = coeffs[-1]
    norm = la * la + lb * lb
    coeffs = [((a * la + b * lb) / norm, (b * la - a * lb) / norm)
              for a, b in coeffs]
    n = len(coeffs) - 1
    segs = newton(coeffs, 5, pi)
    k = max(0, ceil(max(sl for _, sl, _, _ in segs)))
    scaled = [(c[0] * Fraction(5) ** (k * (n - i)),
               c[1] * Fraction(5) ** (k * (n - i)))
              for i, c in enumerate(coeffs)]
    assert all(valuation(c, 5, pi) >= 0 for c in scaled if c != (0, 0))
    sign = -1 if pi == (2, 1) else 1  # i=-2 mod (2+i), i=2 mod (2-i)
    out = ['default(parisize,8000000000);']
    for prec in precs:
        s = sqrt_minus1_mod5prec(prec, sign)
        assert (s * s + 1) % (5 ** prec) == 0
        cs = [coeff_mod5(c, pi, s, prec) if c != (0, 0) else 0
              for c in scaled]
        assert cs[-1] == 1
        out.append(f'cs=[{",".join(str(v) for v in cs)}];')
        out.append('f=Polrev(cs);')
        out.append(f'print("{label} l=5 pi={pi} k={k} prec={prec}");')
        out.append('gettime(); fa=factorpadic(f,5,%d); '
                   'print("  degxexp ",vecsort([[poldegree(fa[i,1]),'
                   'fa[i,2]]|i<-[1..#fa[,1]]])," ms ",gettime());' % prec)
    out.append('\\q')
    return '\n'.join(out) + '\n'


def norm_coeffs(coeffs):
    n = len(coeffs) - 1
    out = [Fraction(0)] * (2 * n + 1)
    for i, (a, b) in enumerate(coeffs):
        if a == 0 and b == 0:
            continue
        for j, (d, e) in enumerate(coeffs):
            out[i + j] += a * d + b * e
    return out


def newton_rational(cs, l):
    pts = [(i, vp_frac(c, l)) for i, c in enumerate(cs) if c != 0]
    hull = []
    for p in pts:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            if (y2 - y1) * (p[0] - x1) >= (p[1] - y1) * (x2 - x1):
                hull.pop()
            else:
                break
        hull.append(p)
    return [(x2 - x1, Fraction(y2 - y1, x2 - x1))
            for (x1, y1), (x2, y2) in zip(hull, hull[1:])]


def gen_norm(coeffs, label, l, precs):
    gaussian = any(c[1] != 0 for c in coeffs)
    cs = norm_coeffs(coeffs) if gaussian else [c[0] for c in coeffs]
    cs = [c / cs[-1] for c in cs]  # monic normalization, roots unchanged
    kind = 'norm' if gaussian else 'direct-rational'
    n = len(cs) - 1
    segs = newton_rational(cs, l)
    k = max(0, ceil(max(sl for _, sl in segs)))
    scaled = [c * Fraction(l) ** (k * (n - i)) for i, c in enumerate(cs)]
    assert all(vp_frac(c, l) >= 0 for c in scaled if c != 0)
    out = ['default(parisize,8000000000);']
    for prec in precs:
        mod = l ** prec
        red = [(c.numerator % mod) * pow(c.denominator % mod, -1, mod) % mod
               if c != 0 else 0 for c in scaled]
        assert red[-1] == 1
        out.append(f'cs=[{",".join(str(v) for v in red)}];')
        out.append('f=Polrev(cs);')
        out.append(f'print("{label} {kind} l={l} k={k} prec={prec} '
                   f'segs={segs}");')
        out.append('gettime(); fa=factorpadic(f,%d,%d); '
                   'print("  degxexp ",vecsort([[poldegree(fa[i,1]),'
                   'fa[i,2]]|i<-[1..#fa[,1]]])," ms ",gettime());'
                   % (l, prec))
    out.append('\\q')
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    mode = sys.argv[1]
    coeffs = parse_poly(open(sys.argv[2]).read())
    label = sys.argv[3]
    if mode == 'l5':
        precs = [int(v) for v in sys.argv[4].split(',')]
        pi = (2, -1) if '--pi' in sys.argv and \
            sys.argv[sys.argv.index('--pi') + 1] == '2-i' else (2, 1)
        sys.stdout.write(gen_l5(coeffs, label, precs, pi))
    elif mode == 'norm':
        l = int(sys.argv[4])
        precs = [int(v) for v in sys.argv[5].split(',')]
        sys.stdout.write(gen_norm(coeffs, label, l, precs))
    else:
        raise SystemExit(f'unknown mode {mode}')
