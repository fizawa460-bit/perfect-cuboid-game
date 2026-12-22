#!/usr/bin/env python3
"""K08 gate for p=7, type 012333 (r=5).

Z: y^6 = f = x^2 (x-1)^3 (x-lam)^3 (x-mu)^3  (a=1 point at infinity).
Dual eigenspace = t=5: P(x) dx / y^5, P divisible by
P0 = x (x-1)^2 (x-lam)^2 (x-mu)^2, deg P <= 8; basis P0, x*P0.
Cartier: P dx/y^5 = y^7 * (P/f^2) dx, so C = y * C_{P1}(P/f^2 dx),
and the result is P' dx/y^5 with P' = N6/f, where N6 is the
x^(7k+6)-coefficient extraction of P * (f^2)^6.
Gate t=1: C(dx/y) = H^{1/7} dx/y with H = [x^6] f.
"""
p = 7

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

def extract6(N):
    return trim([N[7 * k + 6] if 7 * k + 6 < len(N) else 0
                 for k in range(max(1, (len(N) - 7) // 7 + 1))])

for lam, mu in [(2, 3), (3, 5), (4, 6), (2, 4)]:
    f = powp([0, 1], 2)
    for pt in [1, lam, mu]:
        f = mul(f, powp([(-pt) % p, 1], 3))
    P0 = [0, 1]
    for pt in [1, lam, mu]:
        P0 = mul(P0, powp([(-pt) % p, 1], 2))
    cols = []
    for P in [P0, mul([0, 1], P0)]:
        N6 = extract6(mul(P, powp(mul(f, f), 6)))
        Pp, rem = divmodp(N6, f)
        q, rem2 = divmodp(Pp, P0)
        assert rem == [0] and rem2 == [0]
        cols.append((q + [0, 0])[:2])
    det = (cols[0][0] * cols[1][1] - cols[1][0] * cols[0][1]) % p
    # t=1 gate
    N6 = extract6(powp(powp(f, 6), 6))
    scalar, rem = divmodp(N6, powp(f, 5))
    assert rem == [0]
    print(f"lam={lam} mu={mu} det={det} cols={cols} "
          f"t1_scalar={scalar} H={f[6]}")
