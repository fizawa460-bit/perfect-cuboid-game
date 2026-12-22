#!/usr/bin/env python3
"""K08 generalization: dual eigenspace Hasse-Witt determinant.

Type given by a_i = r_i (sum 2p-2) over branch points, one at infinity.
Z0: y^(p-1) = f = prod_{finite} (x-x_i)^{a_i}.
omega side t=1, dual side t=p-2, expected dim = r-3.
Basis P dx/y^t: P divisible by P0 = prod (x-x_i)^{v_i},
v_i = ceil((t*a_i - p + 1 + e_i)/(p-1)), e_i = gcd(p-1, a_i)
(local valuation at the point above x_i), deg P <= deg P0 + dim - 1.
Gate: dim from formula dim(t) = -1 + sum_i {t*a_i/(p-1)} (all r points,
a_inf included) equals basis count; Cartier image divisible as required.
Cartier (t=p-2): P dx/y^t = y^p (P/f^2) dx, so C = y*C_{P1}(P/f^2 dx);
result P' dx/y^t with P' = N/f, N = x^(pk+p-1)-coefficient extraction
of P*(f^2)^(p-1).
A single configuration with det != 0 proves det not identically zero.
"""
from math import gcd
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

def dim_formula(p, a_all, t):
    return -1 + sum(Fraction(t * a, p - 1) % 1 for a in a_all)

def det_at(p, a_fin, pts):
    """a_fin: exponents at finite pts; a_inf determined by sum 2p-2."""
    trim, mul, powp, divmodp = make_ops(p)
    a_inf = 2 * p - 2 - sum(a_fin)
    a_all = a_fin + [a_inf]
    r = len(a_all)
    t = p - 2
    d = dim_formula(p, a_all, t)
    assert d == r - 3, (p, a_all, d)
    assert dim_formula(p, a_all, 1) == 1
    f = [1]
    for a, x in zip(a_fin, pts):
        f = mul(f, powp([(-x) % p, 1], a))
    P0 = [1]
    for a, x in zip(a_fin, pts):
        e = gcd(p - 1, a)
        num = t * a - p + 1 + e
        v = -((-num) // (p - 1))  # ceil
        assert v >= 0
        P0 = mul(P0, powp([(-x) % p, 1], v))
    cols = []
    for j in range(r - 3):
        P = mul(P0, powp([0, 1], j))
        N = mul(P, powp(mul(f, f), p - 1))
        ext = trim([N[p * k + p - 1] if p * k + p - 1 < len(N) else 0
                    for k in range(max(1, (len(N) - p) // p + 1))])
        Pp, rem = divmodp(ext, f)
        q, rem2 = divmodp(Pp, P0)
        assert rem == [0] and rem2 == [0], (p, a_all, pts, rem, rem2)
        cols.append((q + [0] * (r - 3))[:r - 3])
    # determinant of matrix with columns cols
    n = r - 3
    M = [[cols[j][i] for j in range(n)] for i in range(n)]
    det = 1
    for i in range(n):
        piv = next((k for k in range(i, n) if M[k][i] % p), None)
        if piv is None:
            return 0
        if piv != i:
            M[i], M[piv] = M[piv], M[i]
            det = -det
        det = det * M[i][i]
        inv = pow(M[i][i], -1, p)
        for k in range(i + 1, n):
            c = M[k][i] * inv % p
            M[k] = [(M[k][j] - c * M[i][j]) % p for j in range(n)]
    return det % p

cases = [
    # (label, p, a_finite, configs)  points: 0,1 then free params
    ("p=7 012333 (check vs k08_012333.py)", 7, [2, 3, 3, 3],
     [(0, 1, 2, 3), (0, 1, 3, 5), (0, 1, 4, 6), (0, 1, 2, 4)]),
    ("p=7 022233 r=5", 7, [2, 2, 2, 3],
     [(0, 1, 2, 3), (0, 1, 2, 4), (0, 1, 3, 5), (0, 1, 4, 6), (0, 1, 2, 6)]),
    ("p=5 222011 r=5", 5, [2, 2, 1, 1],
     [(0, 1, 2, 3), (0, 1, 2, 4), (0, 1, 3, 4)]),
    ("p=7 112233 r=6", 7, [1, 1, 2, 2, 3],
     [(0, 1, 2, 3, 4), (0, 1, 2, 3, 5), (0, 1, 3, 4, 6)]),
    ("p=7 121233 r=6", 7, [1, 2, 1, 2, 3],
     [(0, 1, 2, 3, 4), (0, 1, 2, 4, 6), (0, 1, 3, 5, 6)]),
    ("p=5 221111 r=6", 5, [2, 2, 1, 1, 1],
     [(0, 1, 2, 3, 4)]),
]
for label, p, a_fin, configs in cases:
    dets = [det_at(p, a_fin, pts) for pts in configs]
    print(f"{label}: dets={dets}  nonzero_somewhere={any(dets)}")

# p=5 221111: the only F5 configuration is the special B configuration
# (det=0 there). Use one F25 configuration: points 0,1,2,3,alpha,
# alpha^2+alpha+2=0. Elements of F25 as pairs (u,v)=u+v*alpha.
def gf25_det():
    p = 5
    def add(a, b): return ((a[0]+b[0]) % p, (a[1]+b[1]) % p)
    def neg(a): return ((-a[0]) % p, (-a[1]) % p)
    def mulf(a, b):
        # alpha^2 = -alpha-2
        return ((a[0]*b[0] - 2*a[1]*b[1]) % p,
                (a[0]*b[1] + a[1]*b[0] - a[1]*b[1]) % p)
    def invf(a):
        for u in range(p):
            for v in range(p):
                if mulf(a, (u, v)) == (1, 0):
                    return (u, v)
        raise ZeroDivisionError
    zero, one = (0, 0), (1, 0)
    def trim(a):
        while len(a) > 1 and a[-1] == zero:
            a.pop()
        return a
    def mul(a, b):
        c = [zero] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                c[i+j] = add(c[i+j], mulf(x, y))
        return trim(c)
    def powp(a, n):
        r = [one]
        for _ in range(n):
            r = mul(r, a)
        return r
    def divmodp(a, b):
        a, b = trim(a[:]), trim(b)
        q = [zero] * max(1, len(a) - len(b) + 1)
        inv = invf(b[-1])
        while len(a) >= len(b) and a != [zero]:
            k = len(a) - len(b)
            coeff = mulf(a[-1], inv)
            q[k] = coeff
            for j in range(len(b)):
                a[k+j] = add(a[k+j], neg(mulf(coeff, b[j])))
            a = trim(a)
        return trim(q), trim(a)
    a_fin = [2, 2, 1, 1, 1]
    pts = [(0,0), (1,0), (2,0), (3,0), (0,1)]  # 0,1,2,3,alpha ; inf a=1
    t = p - 2
    f = [one]
    for a, x in zip(a_fin, pts):
        f = mul(f, powp([neg(x), one], a))
    P0 = [one]
    for a, x in zip(a_fin, pts):
        e = gcd(p - 1, a)
        v = -((-(t*a - p + 1 + e)) // (p - 1))
        P0 = mul(P0, powp([neg(x), one], v))
    cols = []
    for j in range(3):
        P = mul(P0, powp([zero, one], j))
        N = mul(P, powp(mul(f, f), p - 1))
        # Cartier extraction takes p-th roots of coefficients;
        # on F25 the inverse Frobenius is conjugation (u,v)->(u-v,-v).
        def proot(c): return ((c[0]-c[1]) % p, (-c[1]) % p)
        ext = trim([proot(N[p*k+p-1]) if p*k+p-1 < len(N) else zero
                    for k in range(max(1, (len(N)-p)//p + 1))])
        Pp, rem = divmodp(ext, f)
        q, rem2 = divmodp(Pp, P0)
        assert rem == [zero] and rem2 == [zero]
        cols.append((q + [zero]*3)[:3])
    M = [[cols[j][i] for j in range(3)] for i in range(3)]
    det = one
    for i in range(3):
        piv = next(k for k in range(i, 3) if M[k][i] != zero)
        if piv != i:
            M[i], M[piv] = M[piv], M[i]
            det = neg(det)
        det = mulf(det, M[i][i])
        inv = invf(M[i][i])
        for k in range(i+1, 3):
            c = mulf(M[k][i], inv)
            M[k] = [add(M[k][j], neg(mulf(c, M[i][j]))) for j in range(3)]
    return det

print(f"p=5 221111 r=6, F25 config det={gf25_det()} (pair u+v*alpha)")
