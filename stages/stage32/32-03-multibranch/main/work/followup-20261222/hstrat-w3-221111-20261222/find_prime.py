#!/usr/bin/env python3
"""Find primes ell=1 mod 4 where the deg16 Qi-factor of poly_5_1111
has factor type containing 11 or 13 (for Frobenius cycle test on legs).
Parser copied from hstrat-w3-small-20261222/check_w3_small.py (own code,
polynomial text read only, never executed)."""
import re
from fractions import Fraction
import sympy as sp

x = sp.symbols('x')
BASE = '/home/hatch/workspace/stage32-work/stages/stage32/32-03-multibranch/MB104/route-E/e48/'

def add(a, b, s=1):
    out = dict(a)
    for e, (re_, im_) in b.items():
        r, i = out.get(e, (Fraction(0), Fraction(0)))
        out[e] = (r + s * re_, i + s * im_)
    return {e: v for e, v in out.items() if v != (0, 0)}

def mul(a, b):
    out = {}
    for e1, (r1, i1) in a.items():
        for e2, (r2, i2) in b.items():
            r, i = out.get(e1 + e2, (Fraction(0), Fraction(0)))
            out[e1 + e2] = (r + r1 * r2 - i1 * i2, i + r1 * i2 + i1 * r2)
    return {e: v for e, v in out.items() if v != (0, 0)}

def div_scalar(a, b):
    assert set(b) <= {0}
    r2, i2 = b.get(0, (Fraction(0), Fraction(0)))
    den = r2 * r2 + i2 * i2
    assert den != 0
    return {e: ((r * r2 + i * i2) / den, (i * r2 - r * i2) / den)
            for e, (r, i) in a.items()}

def power(a, n):
    out = {0: (Fraction(1), Fraction(0))}
    for _ in range(n):
        out = mul(out, a)
    return out

TOKEN = re.compile(r'\s*(?:(\d+)|([xI])|(.))', re.S)

class Parser:
    def __init__(self, text):
        self.toks = []
        pos = 0
        text = text.strip()
        while pos < len(text):
            m = TOKEN.match(text, pos)
            assert m
            pos = m.end()
            num, var, other = m.groups()
            if num is not None:
                self.toks.append(('num', int(num)))
            elif var is not None:
                self.toks.append((var, var))
            elif other.strip():
                assert other in '+-*/^()'
                self.toks.append((other, other))
        self.i = 0
    def peek(self):
        return self.toks[self.i][0] if self.i < len(self.toks) else None
    def next(self):
        t = self.toks[self.i]; self.i += 1; return t
    def parse(self):
        v = self.expr()
        assert self.i == len(self.toks)
        return v
    def expr(self):
        v = self.term()
        while self.peek() in ('+', '-'):
            op = self.next()[0]
            v = add(v, self.term(), 1 if op == '+' else -1)
        return v
    def term(self):
        v = self.factor()
        while self.peek() in ('*', '/'):
            op = self.next()[0]
            w = self.factor()
            v = mul(v, w) if op == '*' else div_scalar(v, w)
        return v
    def factor(self):
        if self.peek() == '-':
            self.next(); return add({}, self.factor(), -1)
        if self.peek() == '+':
            self.next(); return self.factor()
        v = self.atom()
        if self.peek() == '^':
            self.next()
            kind, n = self.next()
            assert kind == 'num'
            v = power(v, n)
        return v
    def atom(self):
        kind, val = self.next()
        if kind == 'num':
            return {0: (Fraction(val), Fraction(0))}
        if kind == 'x':
            return {1: (Fraction(1), Fraction(0))}
        if kind == 'I':
            return {0: (Fraction(0), Fraction(1))}
        if kind == '(':
            v = self.expr()
            assert self.next()[0] == ')'
            return v
        raise AssertionError(kind)

poly = Parser(open(BASE + 'polys/poly_5_1111.gp').read()).parse()
deg = max(poly)
assert deg == 124 and all(poly.get(k, (0, 0)) == (0, 0) for k in range(1, deg, 2))
g = sum(sp.Rational(poly[2*k][0].numerator, poly[2*k][0].denominator) * x**k
        for k in range(deg//2 + 1) if 2*k in poly)
fac16 = None
for h, e in sp.factor_list(g)[1]:
    if sp.Poly(h, x).degree() == 16:
        fx = sp.Poly(h, x).as_expr().subs(x, x**2)
        for t, m in sp.factor_list(fx, extension=sp.I)[1]:
            tp = sp.Poly(t, x, extension=sp.I)
            if tp.degree() == 16 and fac16 is None:
                d = {}
                for mon, c in tp.as_dict().items():
                    c = sp.expand(c)
                    re_ = sp.Rational(sp.re(c)); im_ = sp.Rational(sp.im(c))
                    d[mon[0]] = (Fraction(int(re_.p), int(re_.q)),
                                 Fraction(int(im_.p), int(im_.q)))
                lead_r, lead_i = d[16]
                den = lead_r*lead_r + lead_i*lead_i
                fac16 = {k: ((r*lead_r + i*lead_i)/den, (i*lead_r - r*lead_i)/den)
                         for k, (r, i) in d.items()}
print('deg16 factor found, coeffs', len(fac16))

def primes_upto(n):
    sieve = [True]*(n+1)
    out = []
    for p in range(2, n+1):
        if sieve[p]:
            out.append(p)
            for q in range(p*p, n+1, p):
                sieve[q] = False
    return out

hits = []
for ell in primes_upto(2000):
    if ell % 4 != 1:
        continue
    a = next(t for t in range(2, ell) if (t*t+1) % ell == 0)
    for emb in (a, ell-a):
        coeffs = {}
        ok = True
        for e in range(17):
            r, i = fac16.get(e, (Fraction(0), Fraction(0)))
            if r.denominator % ell == 0 or i.denominator % ell == 0:
                ok = False; break
            coeffs[e] = (int(r.numerator)*pow(int(r.denominator), -1, ell)
                         + emb*int(i.numerator)*pow(int(i.denominator), -1, ell)) % ell
        if not ok or coeffs[16] == 0:
            continue
        f = sum(c*x**e for e, c in coeffs.items())
        p = sp.Poly(f, x, modulus=ell)
        if p.degree() != 16 or sp.gcd(p, p.diff()).degree() != 0:
            continue
        degs = tuple(sorted((sp.Poly(t, x).degree()
                             for t, m in sp.factor_list(f, modulus=ell)[1]
                             for _ in range(m)), reverse=True))
        if 13 in degs or 11 in degs:
            hits.append((ell, emb, degs))
print('hits (ell, i mod ell, type):')
for h in hits[:30]:
    print(h)
print('total hits', len(hits))
