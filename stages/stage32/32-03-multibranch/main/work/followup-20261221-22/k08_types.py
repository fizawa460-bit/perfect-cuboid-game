#!/usr/bin/env python3
"""K08 (dual eigenspace Hasse-Witt determinant not identically zero),
generalised from k08_012333.py to arbitrary types.

Type: digits a_i (i=1..r, a_i>0), sum a_i = 2(p-1), a_i <= p-1.
Auxiliary cyclic cover Z0: y^(p-1) = f = prod_{finite} (x-x_i)^(a_i),
one point placed at infinity.  Dual eigenspace t=p-2:
  P dx / y^(p-2),  ord_i(P) >= ceil(t*a_i/(p-1) - 1 + 1/e_i),
  e_i = (p-1)/gcd(p-1,a_i);  deg P <= floor(t*S/(p-1) - 1 - 1/e_inf),
  S = deg f, e_inf = (p-1)/gcd(p-1,S).
Basis P0*x^j; count must equal r-3 (dimension formula gate).
Cartier: P dx/y^(p-2) = y^p * P dx/f^2, so
  C = y * C_{P1}(P/f^2 dx),  P' = N/f,
  N = x^(pk+p-1)-coefficient extraction of P*(f^2)^(p-1).
Gate: P' divisible by f? (no: N divisible by f, quotient divisible
by P0, degree within bound) -- asserted for every basis element.
A type passes if det != 0 for some configuration of distinct finite
points (then det, a polynomial in the points, is not identically 0,
so the general configuration is ordinary for that type).
"""
import itertools, math, random
from fractions import Fraction

def make_ops(p):
    def trim(a):
        a = [x % p for x in a]
        while len(a) > 1 and a[-1] == 0:
            a.pop()
        return a
    def mul(a, b):
        c = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                c[i + j] = (c[i + j] + x * y) % p
        return trim(c)
    def powp(a, n):
        r = [1]
        for _ in range(n):
            r = mul(r, a)
        return r
    def divmodp(a, b):
        a, b = trim(a[:]), trim(b)
        q = [0] * max(1, len(a) - len(b) + 1)
        inv = pow(b[-1], -1, p)
        while len(a) >= len(b) and a != [0]:
            k = len(a) - len(b)
            coeff = a[-1] * inv % p
            q[k] = coeff
            for j in range(len(b)):
                a[k + j] = (a[k + j] - coeff * b[j]) % p
            a = trim(a)
        return trim(q), trim(a)
    return trim, mul, powp, divmodp

def det_mod(mat, p):
    n = len(mat)
    if n == 0:
        return 1 % p
    m = [row[:] for row in mat]
    det = 1
    for col in range(n):
        piv = next((r for r in range(col, n) if m[r][col] % p), None)
        if piv is None:
            return 0
        if piv != col:
            m[col], m[piv] = m[piv], m[col]
            det = -det
        det = det * m[col][col] % p
        inv = pow(m[col][col], -1, p)
        for r in range(col + 1, n):
            factor = m[r][col] * inv % p
            for c in range(col, n):
                m[r][c] = (m[r][c] - factor * m[col][c]) % p
    return det % p

def k08_det(p, digits, points):
    """digits: all r digits (incl. infinity point, last); points: finite pts."""
    trim, mul, powp, divmodp = make_ops(p)
    n, t = p - 1, p - 2
    finite_a = digits[:-1]
    assert len(points) == len(finite_a)
    f = [1]
    for pt, a in zip(points, finite_a):
        f = mul(f, powp([(-pt) % p, 1], a))
    S = sum(finite_a)
    e_inf = n // math.gcd(n, S)
    dmax = math.floor(Fraction(t * S, n) - 1 - Fraction(1, e_inf))
    P0 = [1]
    for pt, a in zip(points, finite_a):
        e_i = n // math.gcd(n, a)
        ord_i = math.ceil(Fraction(t * a, n) - 1 + Fraction(1, e_i))
        if ord_i > 0:
            P0 = mul(P0, powp([(-pt) % p, 1], ord_i))
    dim = dmax - (len(P0) - 1) + 1
    r = len(digits)
    assert dim == r - 3, (p, digits, dim, r - 3)
    if dim == 0:
        return 1  # empty determinant; r=3 not in scope anyway
    f2pow = powp(mul(f, f), p - 1)
    cols = []
    for j in range(dim):
        P = mul(P0, powp([0, 1], j))
        prod = mul(P, f2pow)
        N = trim([prod[p * k + p - 1] if p * k + p - 1 < len(prod) else 0
                  for k in range(max(1, (len(prod) - p) // p + 1))])
        Pp, rem = divmodp(N, f)
        q, rem2 = divmodp(Pp, P0)
        assert rem == [0] and rem2 == [0], (p, digits, points, j)
        assert len(q) - 1 < dim, (p, digits, points, j, q)
        cols.append((q + [0] * dim)[:dim])
    mat = [[cols[j][i] for j in range(dim)] for i in range(dim)]
    return det_mod(mat, p)

def try_type(p, digits_all, trials=400, seed=0):
    """digits_all: 6 B-digits (zeros allowed) or r digits; try each
    choice of infinity point among nonzero digits, search configs."""
    nz = [a for a in digits_all if a > 0]
    r = len(nz)
    if r < 4:
        return None  # r-3 <= 0, outside K08 scope
    rng = random.Random(seed)
    # order infinity choices: largest digit first (matches 012333 gate)
    order = sorted(range(r), key=lambda i: -nz[i])
    for inf_idx in order:
        digits = [a for i, a in enumerate(nz) if i != inf_idx] + [nz[inf_idx]]
        m = r - 1
        configs = []
        if m <= p:
            # fix first two points 0,1; enumerate/randomise the rest
            rest_pool = [x for x in range(p) if x not in (0, 1)]
            if m - 2 <= len(rest_pool):
                combos = list(itertools.permutations(rest_pool, m - 2))
                rng.shuffle(combos)
                configs = [(0, 1) + c for c in combos[:trials]]
        for pts in configs:
            d = k08_det(p, digits, list(pts))
            if d != 0:
                return (digits, pts, d)
    return False

def b_types(p):
    """6 digits, sum 2p-2, each 0..(p-1)//2, sorted descending."""
    out = []
    def rec(left, maxv, cur):
        if len(cur) == 6:
            if left == 0:
                out.append(tuple(cur))
            return
        for v in range(min(maxv, left), -1, -1):
            if left - v > (5 - len(cur)) * v:
                continue
            rec(left - v, v, cur + [v])
    rec(2 * p - 2, (p - 1) // 2, [])
    return out

def all_types(p):
    """r=5,6 positive digits <=p-1, sum 2p-2, sorted descending."""
    out = []
    for r in (5, 6):
        def rec(left, maxv, cur):
            if len(cur) == r:
                if left == 0:
                    out.append(tuple(cur))
                return
            for v in range(min(maxv, left - (r - len(cur) - 1)), 0, -1):
                if left - v > (r - len(cur) - 1) * v:
                    continue
                rec(left - v, v, cur + [v])
        rec(2 * p - 2, p - 1, [])
    return out

if __name__ == "__main__":
    # gate: reproduce 012333 known dets (infinity digit 1 in old script;
    # here digits finite [2,3,3,3], inf 1, points 0,1,lam,mu)
    for lam, mu, expect in [(2, 3, 1), (3, 5, 4), (4, 6, 3), (2, 4, 0)]:
        d = k08_det(7, [2, 3, 3, 3, 1], [0, 1, lam, mu])
        print(f"gate 012333 lam={lam} mu={mu} det={d} expect={expect}")
        assert d == expect
    for p in (5, 7, 11, 13):
        types = b_types(p)
        passed, failed, skipped = [], [], []
        for ty in types:
            res = try_type(p, ty, trials=200, seed=p)
            if res is None:
                skipped.append(ty)
            elif res:
                passed.append(ty)
            else:
                failed.append(ty)
        print(f"p={p} B-types={len(types)} pass={len(passed)} "
              f"fail={failed} skip(r<4)={skipped}")
    for p in (5, 7):
        types = all_types(p)
        passed, failed = [], []
        for ty in types:
            res = try_type(p, ty, trials=400, seed=p + 100)
            (passed if res else failed).append(ty)
        print(f"p={p} all r=5,6 types={len(types)} pass={len(passed)} "
              f"fail={failed}")
