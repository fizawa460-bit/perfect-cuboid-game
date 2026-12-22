#!/usr/bin/env python3
"""Parse a PARI/gp polynomial TEXT file as data (own parser; the file is
never executed). Handles: plain polynomial expression (possibly wrapped
over lines, optional 'name =' prefix, trailing ';'), Gaussian rational
coefficients in forms a, a/b, a*I, I, a+b*I, (a+b*I), and a coefficient
vector [c0, c1, ..., cn] (ascending, Polrev order) if the whole file is
a bracketed list. Returns coeffs[i] = (re, im) Fractions for x^i.
"""
import re
from fractions import Fraction
from math import gcd


def _split_top(s, seps):
    parts, depth, cur = [], 0, ''
    for ch in s:
        if ch in '([':
            depth += 1
        elif ch in ')]':
            depth -= 1
        if ch in seps and depth == 0 and cur.strip():
            parts.append(cur)
            cur = ch if ch in '+-' else ''
        else:
            cur += ch
    if cur.strip():
        parts.append(cur)
    return parts


def parse_gauss(s):
    s = s.strip().replace(' ', '')
    while s.startswith('(') and s.endswith(')'):
        s = s[1:-1].strip()
    if s in ('', '+'):
        return (Fraction(1), Fraction(0))
    if s == '-':
        return (Fraction(-1), Fraction(0))
    parts = _split_top(s, '+-')
    re_, im = Fraction(0), Fraction(0)
    for p in parts:
        p = p.strip()
        sign = 1
        if p.startswith('+'):
            p = p[1:]
        elif p.startswith('-'):
            sign, p = -1, p[1:]
        if 'I' in p:
            q = p.replace('*I', '').replace('I', '').strip().strip('*')
            v = Fraction(1) if q == '' else Fraction(q)
            im += sign * v
        elif p:
            re_ += sign * Fraction(p)
    return (re_, im)


def parse_poly(text):
    # PARI write() appends: a file may contain the same polynomial
    # twice as identical lines. Drop exact duplicate lines; if several
    # distinct lines each contain x^, keep the longest (complete) one.
    lines = [ln.strip() for ln in text.strip().splitlines() if ln.strip()]
    uniq = list(dict.fromkeys(lines))
    cand = [ln for ln in uniq if 'x^' in ln]
    if len(cand) > 1:
        import sys
        print(f'WARNING: {len(cand)} distinct poly lines, '
              f'using longest', file=sys.stderr)
        text = max(cand, key=len)
    elif cand:
        text = cand[0]
    s = ' '.join(text.strip().split())
    s = s.rstrip(';').strip()
    # optional assignment prefix 'name = ...'
    m = re.match(r'^[A-Za-z_][A-Za-z0-9_]*\s*=\s*(.*)$', s)
    if m:
        s = m.group(1).rstrip(';').strip()
    if s.startswith('[') and s.endswith(']'):
        items = _split_top(s[1:-1], ',')
        return [parse_gauss(it) for it in items]  # ascending assumed
    coeffs = {}
    for t in _split_top(s.replace(' ', ''), '+-'):
        t = t.strip()
        sign = 1
        if t.startswith('+'):
            t = t[1:]
        elif t.startswith('-'):
            sign, t = -1, t[1:]
        m = re.match(r'^(.*)\*x\^(\d+)$', t)
        if m:
            c, deg = parse_gauss(m.group(1)), int(m.group(2))
        elif re.match(r'^x\^(\d+)$', t):
            c, deg = (Fraction(1), Fraction(0)), int(t[2:])
        elif t.endswith('*x'):
            c, deg = parse_gauss(t[:-2]), 1
        elif t == 'x':
            c, deg = (Fraction(1), Fraction(0)), 1
        else:
            c, deg = parse_gauss(t), 0
        c = (sign * c[0], sign * c[1])
        old = coeffs.get(deg, (Fraction(0), Fraction(0)))
        coeffs[deg] = (old[0] + c[0], old[1] + c[1])  # sum same-degree
    n = max(coeffs)
    return [coeffs.get(i, (Fraction(0), Fraction(0))) for i in range(n + 1)]


def vp_int(n, l):
    if n == 0:
        return None
    v = 0
    while n % l == 0:
        n //= l
        v += 1
    return v


def vp_frac(fr, l):
    if fr == 0:
        return None
    return vp_int(fr.numerator, l) - vp_int(fr.denominator, l)


def gdiv(z, pi):
    a, b = z
    c, d = pi
    N = c * c + d * d
    nr, ni = a * c + b * d, b * c - a * d
    if nr % N == 0 and ni % N == 0:
        return (nr // N, ni // N)
    return None


def valuation(c, l, prime=None):
    """v normalized v(l)=1 for odd l; for l=2, v_{(1+i)} (v(2)=2)."""
    re_, im = c
    if re_ == 0 and im == 0:
        return None
    if l == 2:
        return Fraction(vp_frac(re_ * re_ + im * im, 2))
    if prime is not None:  # split prime pi above l
        den = re_.denominator * im.denominator // gcd(
            re_.denominator, im.denominator)
        z = (int(re_ * den), int(im * den))
        v = 0
        while True:
            q = gdiv(z, prime)
            if q is None:
                break
            z, v = q, v + 1
        return Fraction(v - vp_int(den, l))
    return Fraction(vp_frac(re_ * re_ + im * im, l), 2)


def newton(coeffs, l, prime=None):
    pts = [(i, valuation(c, l, prime)) for i, c in enumerate(coeffs)]
    pts = [(i, v) for i, v in pts if v is not None]
    hull = []
    for p in pts:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            if (y2 - y1) * (p[0] - x1) >= (p[1] - y1) * (x2 - x1):
                hull.pop()
            else:
                break
        hull.append(p)
    return [(x2 - x1, Fraction(y2 - y1, x2 - x1), x1, y1)
            for (x1, y1), (x2, y2) in zip(hull, hull[1:])]
