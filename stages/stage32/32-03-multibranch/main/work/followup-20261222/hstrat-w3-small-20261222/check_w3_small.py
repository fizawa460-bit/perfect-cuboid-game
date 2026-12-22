#!/usr/bin/env python3
"""W3 premise, small undecidable blocks (2026-12-22).

Own parser for the existing .gp polynomial *texts* (numbers, x, I,
+ - * / ^ parentheses only; file content is never executed/evaluated
as code).  Polynomials are read as plain text from the local clone
working tree (route-E/e48/...); repo scripts are not run.

Criterion (record, hstrat-weird-combos-w3-premise-20261219.md S1):
Omega=8, d=1: need G_K (K=Q(i)) transitive on Omega (poly irreducible
over Q(i)) and an element with a prime cycle r, 4 < r <= 5, i.e. r=5.
Cycle types are read from factor degrees mod a prime ideal above
ell = 1 mod 4 (i -> a or i -> -a, a^2=-1 mod ell; both primes above
ell give Frobenius elements of G_K), ell not dividing denominators,
separability mod ell checked (gcd(f,f')=1), degree kept.

Also recorded: exact structural obstructions (even polynomial =>
root pairing {r,-r} is Galois invariant => imprimitive if transitive).
"""
import re, sys
from collections import Counter
from fractions import Fraction
import sympy as sp

x = sp.symbols('x')
BASE = '/home/hatch/workspace/stage32-work/stages/stage32/32-03-multibranch/MB104/route-E/e48/'

# ---------- safe parser: polynomial in x over Q(i) ----------
# value = dict {exponent: (re, im)} with Fraction parts; scalars are exp 0.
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
    assert set(b) <= {0}, 'division by non-scalar'
    r2, i2 = b.get(0, (Fraction(0), Fraction(0)))
    den = r2 * r2 + i2 * i2
    assert den != 0
    return {e: ((r * r2 + i * i2) / den, (i * r2 - r * i2) / den)
            for e, (r, i) in a.items()}

def power(a, n):
    assert n >= 0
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
            assert m, text[pos:pos + 20]
            pos = m.end()
            num, var, other = m.groups()
            if num is not None:
                self.toks.append(('num', int(num)))
            elif var is not None:
                self.toks.append((var, var))
            elif other.strip():
                assert other in '+-*/^()', repr(other)
                self.toks.append((other, other))
        self.i = 0

    def peek(self):
        return self.toks[self.i][0] if self.i < len(self.toks) else None

    def next(self):
        t = self.toks[self.i]; self.i += 1; return t

    def parse(self):
        v = self.expr()
        assert self.i == len(self.toks), 'trailing tokens'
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

def load(relpath):
    text = open(BASE + relpath).read()
    return Parser(text).parse(), len(text.encode())

def to_sympy(poly):
    return sum((sp.Rational(r.numerator, r.denominator)
                + sp.I * sp.Rational(i.numerator, i.denominator)) * x**e
               for e, (r, i) in poly.items())

def factor_degrees_Qi(poly):
    f = to_sympy(poly)
    fac = sp.factor_list(f, extension=sp.I)[1]
    return sorted(sp.Poly(g, x, extension=sp.I).degree()
                  for g, e in fac for _ in range(e)), fac

def primes_upto(n):
    sieve = [True] * (n + 1)
    out = []
    for p in range(2, n + 1):
        if sieve[p]:
            out.append(p)
            for q in range(p * p, n + 1, p):
                sieve[q] = False
    return out

EXAMPLES = {}

def scan_mod(poly, deg, ell_max=2000):
    """Factor degrees mod prime ideals above ell=1 mod 4, both embeddings."""
    EXAMPLES.clear()
    hist = Counter()
    hits5 = []
    skipped = 0
    used = 0
    for ell in primes_upto(ell_max):
        if ell % 4 != 1:
            continue
        a = next(t for t in range(2, ell) if (t * t + 1) % ell == 0)
        for emb in (a, ell - a):
            coeffs = {}
            ok = True
            for e in range(deg + 1):
                r, i = poly.get(e, (Fraction(0), Fraction(0)))
                if r.denominator % ell == 0 or i.denominator % ell == 0:
                    ok = False; break
                coeffs[e] = (int(r.numerator) * pow(int(r.denominator), -1, ell)
                             + emb * int(i.numerator) * pow(int(i.denominator), -1, ell)) % ell
            if not ok or coeffs[deg] == 0:
                skipped += 1; continue
            f = sum(c * x**e for e, c in coeffs.items())
            p = sp.Poly(f, x, modulus=ell)
            if p.degree() != deg or sp.gcd(p, p.diff()).degree() != 0:
                skipped += 1; continue
            degs = tuple(sorted((sp.Poly(g, x).degree()
                                 for g, m in sp.factor_list(f, modulus=ell)[1]
                                 for _ in range(m)), reverse=True))
            assert sum(degs) == deg
            hist[degs] += 1
            EXAMPLES.setdefault((deg, degs), (ell, emb))
            used += 1
            if 5 in degs:
                hits5.append((ell, emb, degs))
    return hist, hits5, used, skipped

def report(name, relpath, expect_deg):
    poly, nbytes = load(relpath)
    deg = max(poly)
    assert deg == expect_deg, (name, deg)
    lead = poly[deg]
    sep = sp.gcd(sp.Poly(to_sympy(poly), x, extension=sp.I),
                 sp.Poly(sp.diff(to_sympy(poly), x), x, extension=sp.I)).degree() == 0
    qi, fac = factor_degrees_Qi(poly)
    odd_zero = all(poly.get(e, (0, 0)) == (0, 0) for e in range(1, deg, 2))
    print(f'{name}: file={relpath} bytes={nbytes} deg={deg} lead={lead} '
          f'separable_over_Qi={sep} factor_degrees_Qi={qi} odd_coeffs_all_zero={odd_zero}')
    return poly, fac

STAGE = sys.argv[1] if len(sys.argv) > 1 else 'p7'

# ---------- p=7 small blocks ----------
for name, rel in ([('p7 003333', 'deg7/polys/poly7_003333_w0.gp'),
                  ('p7 030333', 'deg7/polys/poly7_030333_w0.gp')]
                  if STAGE == 'p7' else []):
    poly, _ = report(name, rel, 8)
    hist, hits, used, skipped = scan_mod(poly, 8)
    print(f'  mod ell=1(4), ell<=2000, both embeddings: used={used} skipped={skipped}')
    print(f'  cycle-type histogram: {dict(sorted(hist.items()))}')
    print(f'  types containing a 5-cycle (Jordan r=5): {hits[:5]} total={len(hits)}')
    print(f'  first example (ell,emb) per type: '
          f'{ {t: EXAMPLES[(8, t)] for t in sorted(hist)} }')
    # identification consistency gate: 7-adic Newton polygon (7 inert in Q(i),
    # uniformiser 7, v(coeff)=min(v7(re),v7(im))).  Record: good-leg upper
    # bound 0 (003333) / 1 (030333); W2 record: 030333 has 7 roots with e=7
    # and 1 unramified root at ell=7.
    def v7(fr):
        if fr == 0:
            return None
        n, d, v = abs(fr.numerator), fr.denominator, 0
        while n % 7 == 0:
            n //= 7; v += 1
        while d % 7 == 0:
            d //= 7; v -= 1
        return v
    pts = []
    for e in range(9):
        r, i = poly.get(e, (Fraction(0), Fraction(0)))
        vs = [v for v in (v7(r), v7(i)) if v is not None]
        if vs:
            pts.append((e, min(vs)))
    hull = []
    for p in pts:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            # pop middle point if it lies on/above line hull[-2] -> p
            if (y2 - y1) * (p[0] - x1) >= (p[1] - y1) * (x2 - x1):
                hull.pop()
            else:
                break
        hull.append(p)
    segs = [(hull[k + 1][0] - hull[k][0],
             Fraction(hull[k + 1][1] - hull[k][1], hull[k + 1][0] - hull[k][0]))
            for k in range(len(hull) - 1)]
    print(f'  7-adic Newton points (exp,v)={pts}')
    print(f'  7-adic Newton segments (length,slope)={segs}')

if STAGE in ('gate','all'):
    # gate: reproduce the known p=5 8-point Jordan hit [5,3] at ell=17
    # (record hstrat-weird-combos-w3-premise-20261219.md table) with this parser/scan
    poly0211, fac0211 = report('p5 0211 layer (gate)', 'polys/poly_5_0211.gp', 40)
    print('  gate factor degrees over Q(i) above; degree-8 factor scan:')
    # extract degree-8 factor coefficients back to dict form
    for g, e in fac0211:
        if sp.Poly(g, x, extension=sp.I).degree() == 8:
            gp = sp.Poly(g, x, extension=sp.I)
            d = {}
            for mon, c in gp.as_dict().items():
                c = sp.expand(c)
                re_ = sp.Rational(sp.re(c)); im_ = sp.Rational(sp.im(c))
                d[mon[0]] = (Fraction(int(re_.p), int(re_.q)),
                             Fraction(int(im_.p), int(im_.q)))
            hist, hits, used, skipped = scan_mod(d, 8, ell_max=200)
            print(f'  gate deg8 factor: used={used} skipped={skipped} '
                  f'5-cycle hits (ell,emb,type)={hits[:5]} total={len(hits)}')

if STAGE in ('p5','all'):
    # ---------- p=5 221111 layer ----------
    # poly_5_1111.gp: degree 124 = 8+32+84 over Q (record).  It is even
    # (checked below), so factor g(y), f(x)=g(x^2), degree 62, over Q;
    # each factor h(y) gives the even factor h(x^2) of f.  Factoring the
    # degree-124 polynomial over Q(i) directly was too slow in sympy
    # (>240s, stopped); the y=x^2 reduction is exact.
    poly1111, nbytes = load('polys/poly_5_1111.gp')
    deg = max(poly1111)
    odd_zero = all(poly1111.get(k, (0, 0)) == (0, 0) for k in range(1, deg, 2))
    imag_zero = all(i == 0 for r, i in poly1111.values())
    print(f'p5 1111 layer: bytes={nbytes} deg={deg} odd_coeffs_all_zero={odd_zero} '
          f'coeffs_rational={imag_zero}')
    assert odd_zero and imag_zero
    g = sum(sp.Rational(poly1111[2 * k][0].numerator,
                        poly1111[2 * k][0].denominator) * x**k
            for k in range(deg // 2 + 1) if 2 * k in poly1111)
    fac_g = sp.factor_list(g)[1]
    print(f'  g(y)=f(sqrt(y)) factor degrees over Q: '
          f'{sorted(sp.Poly(h, x).degree() for h, e in fac_g for _ in range(e))}')
    for h, e in fac_g:
        hp = sp.Poly(h, x)
        dh = hp.degree()
        # factor h(x^2) over Q(i)
        fx = hp.as_expr().subs(x, x**2)
        fac_qi = sp.factor_list(fx, extension=sp.I)[1]
        degs_qi = sorted(sp.Poly(t, x, extension=sp.I).degree()
                         for t, m in fac_qi for _ in range(m))
        print(f'  h deg={dh} mult={e}: h(x^2) deg={2*dh} '
              f'factor_degrees_Qi={degs_qi} even=True')
        if 2 * dh == 8:
            d = {}
            for mon, c in sp.Poly(fx, x).as_dict().items():
                c = sp.Rational(c)
                d[mon[0]] = (Fraction(int(c.p), int(c.q)), Fraction(0))
            hist, hits, used, skipped = scan_mod(d, 8)
            print(f'    deg8 factor mod ell scan: used={used} skipped={skipped}')
            print(f'    cycle-type histogram: {dict(sorted(hist.items()))}')
            print(f'    types containing a 5-cycle: total={len(hits)}')

        if 2 * dh == 32:
            for t, m in fac_qi:
                tp = sp.Poly(t, x, extension=sp.I)
                d = {}
                for mon, c in tp.as_dict().items():
                    c = sp.expand(c)
                    re_ = sp.Rational(sp.re(c)); im_ = sp.Rational(sp.im(c))
                    d[mon[0]] = (Fraction(int(re_.p), int(re_.q)),
                                 Fraction(int(im_.p), int(im_.q)))
                odd_zero = all(d.get(k, (0, 0)) == (0, 0) for k in range(1, 17, 2))
                # normalise to monic for scan (leading coeff may not be 1)
                lead_r, lead_i = d[16]
                print(f'    deg16 Qi-factor: mult={m} odd_coeffs_all_zero={odd_zero} '
                      f'lead=({lead_r},{lead_i})')
                # divide by leading coefficient (Gaussian rational)
                den = lead_r * lead_r + lead_i * lead_i
                dm = {}
                for k, (r, i) in d.items():
                    dm[k] = ((r * lead_r + i * lead_i) / den,
                             (i * lead_r - r * lead_i) / den)
                hist, hits, used, skipped = scan_mod(dm, 16, ell_max=1000)
                big = {t2: c for t2, c in hist.items() if 11 in t2 or 13 in t2}
                print(f'      mod ell scan deg16: used={used} skipped={skipped} '
                      f'types_with_11_or_13={big}')
                print(f'      cycle-type histogram: {dict(sorted(hist.items()))}')
