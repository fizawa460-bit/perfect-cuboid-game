#!/usr/bin/env python3
"""K08 over F_{p^2} configurations, for types where F_p has too few
points (p=5, r=6: finite points would exhaust F_5 = special config).
Same identification as k08_types.py; field elements a+b*theta,
theta^2 = d (non-residue mod p)."""
import math, random
from fractions import Fraction

class GF2:
    def __init__(self, p, d):
        self.p, self.d = p, d
        self.zero, self.one = (0, 0), (1, 0)
    def add(self, x, y): return ((x[0]+y[0]) % self.p, (x[1]+y[1]) % self.p)
    def neg(self, x): return ((-x[0]) % self.p, (-x[1]) % self.p)
    def mul(self, x, y):
        return ((x[0]*y[0] + self.d*x[1]*y[1]) % self.p,
                (x[0]*y[1] + x[1]*y[0]) % self.p)
    def inv(self, x):
        den = pow((x[0]*x[0] - self.d*x[1]*x[1]) % self.p, -1, self.p)
        return (x[0]*den % self.p, -x[1]*den % self.p)
    def is0(self, x): return x == self.zero
    def elems(self):
        return [(a, b) for a in range(self.p) for b in range(self.p)]

def k08_det_ext(F, p, digits, points):
    n, t = p - 1, p - 2
    finite_a = digits[:-1]
    def trim(a):
        a = a[:]
        while len(a) > 1 and F.is0(a[-1]):
            a.pop()
        return a
    def mul(a, b):
        c = [F.zero] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                c[i+j] = F.add(c[i+j], F.mul(x, y))
        return trim(c)
    def powp(a, k):
        r = [F.one]
        for _ in range(k):
            r = mul(r, a)
        return r
    def divmodp(a, b):
        a, b = trim(a[:]), trim(b)
        q = [F.zero] * max(1, len(a) - len(b) + 1)
        inv = F.inv(b[-1])
        while len(a) >= len(b) and not (len(a) == 1 and F.is0(a[0])):
            k = len(a) - len(b)
            coeff = F.mul(a[-1], inv)
            q[k] = coeff
            for j in range(len(b)):
                a[k+j] = F.add(a[k+j], F.neg(F.mul(coeff, b[j])))
            a = trim(a)
        return trim(q), trim(a)
    f = [F.one]
    for pt, a in zip(points, finite_a):
        f = mul(f, powp([F.neg(pt), F.one], a))
    S = sum(finite_a)
    e_inf = n // math.gcd(n, S)
    dmax = math.floor(Fraction(t*S, n) - 1 - Fraction(1, e_inf))
    P0 = [F.one]
    for pt, a in zip(points, finite_a):
        e_i = n // math.gcd(n, a)
        ord_i = math.ceil(Fraction(t*a, n) - 1 + Fraction(1, e_i))
        if ord_i > 0:
            P0 = mul(P0, powp([F.neg(pt), F.one], ord_i))
    dim = dmax - (len(P0) - 1) + 1
    assert dim == len(digits) - 3, (digits, dim)
    f2pow = powp(mul(f, f), p - 1)
    cols = []
    for j in range(dim):
        P = mul(P0, powp([F.zero, F.one], j))
        prod = mul(P, f2pow)
        # Cartier extraction, then coefficient-wise p-th root
        # (Frobenius inverse on F_{p^2}: (a,b) -> (a,-b) for theta^2=2,p=5;
        #  in general a -> a^p)
        def proot(x):
            r = F.one
            for _ in range(p):
                r = F.mul(r, x)
            return r
        N = trim([proot(prod[p*k+p-1]) if p*k+p-1 < len(prod) else F.zero
                  for k in range(max(1, (len(prod)-p)//p + 1))])
        Pp, rem = divmodp(N, f)
        q, rem2 = divmodp(Pp, P0)
        assert rem == [F.zero] and rem2 == [F.zero]
        cols.append((q + [F.zero]*dim)[:dim])
    # determinant over GF2
    m = [[cols[j][i] for j in range(dim)] for i in range(dim)]
    det = F.one
    for col in range(dim):
        piv = next((r for r in range(col, dim) if not F.is0(m[r][col])), None)
        if piv is None:
            return F.zero
        if piv != col:
            m[col], m[piv] = m[piv], m[col]
            det = F.neg(det)
        det = F.mul(det, m[col][col])
        inv = F.inv(m[col][col])
        for r in range(col+1, dim):
            factor = F.mul(m[r][col], inv)
            for c in range(col, dim):
                m[r][c] = F.add(m[r][c], F.neg(F.mul(factor, m[col][c])))
    return det

if __name__ == "__main__":
    rng = random.Random(5)
    F = GF2(5, 2)
    for ty in [(2,2,1,1,1,1), (3,1,1,1,1,1)]:
        found = None
        for trial in range(300):
            pts = rng.sample(F.elems(), 5)
            d = k08_det_ext(F, 5, list(ty[1:]) + [ty[0]], pts)
            if not F.is0(d):
                found = (pts, d)
                break
        print(f"p=5 type={ty} F25 det nonzero example: {found}")
