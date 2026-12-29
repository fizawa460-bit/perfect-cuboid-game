# Connected Hurwitz counts (tuples/n!) for arbitrary cycle types, via Murnaghan-Nakayama.
from functools import lru_cache
from math import factorial, comb
from fractions import Fraction
from itertools import product
from collections import Counter
def partitions(n, mx=None):
    if mx is None: mx = n
    if n == 0: yield (); return
    for k in range(min(n, mx), 0, -1):
        for r in partitions(n-k, k): yield (k,) + r
@lru_cache(None)
def chi(lam, mu):
    # MN rule: remove a rim hook of length mu[0]
    if not mu: return 1 if not lam else 0
    r = mu[0]; rest = mu[1:]
    L = len(lam)
    beta = [lam[i] + (L-1-i) for i in range(L)]  # distinct, decreasing
    bs = set(beta); tot = 0
    for b in beta:
        nb = b - r
        if nb < 0 or nb in bs: continue
        sign = (-1) ** sum(1 for c in beta if nb < c < b)
        newb = sorted([c for c in beta if c != b] + [nb], reverse=True)
        L2 = len(newb)
        nl = tuple(x for x in (newb[i] - (L2-1-i) for i in range(L2)) if x > 0)
        tot += sign * chi(nl, rest)
    return tot
def classize(n, mu):
    c = Counter(mu); d = 1
    for k, m in c.items(): d *= k**m * factorial(m)
    return factorial(n) // d
@lru_cache(None)
def Tdis(n, mus):
    if n == 0: return 1
    s = Fraction(0)
    for lam in partitions(n):
        d = chi(lam, (1,)*n); pr = Fraction(1)
        for mu in mus: pr *= chi(lam, mu)
        s += pr / Fraction(d) ** (len(mus) - 2)
    tot = 1
    for mu in mus: tot *= classize(n, mu)
    r = s * tot / factorial(n); assert r.denominator == 1; return int(r)
def submultisets(mu, a):
    c = sorted(Counter(mu).items())
    def rec(i, rem):
        if i == len(c):
            if rem == 0: yield ()
            return
        k, m = c[i]
        for t in range(min(m, rem // k) + 1):
            for r in rec(i+1, rem - t*k): yield (k,)*t + r
    for s in rec(0, a): yield tuple(sorted(s, reverse=True))
def minus(mu, nu):
    c = Counter(mu); c.subtract(Counter(nu))
    return tuple(sorted((k for k, m in c.items() for _ in range(m)), reverse=True))
@lru_cache(None)
def Tcon(n, mus):
    t = Tdis(n, mus)
    for a in range(1, n):
        for nus in product(*[list(submultisets(mu, a)) for mu in mus]):
            c = Tcon(a, nus)
            if c: t -= comb(n-1, a-1) * c * Tdis(n-a, tuple(minus(mu, nu) for mu, nu in zip(mus, nus)))
    return t
def H(n, mus):
    """connected Hurwitz number (weighted by 1/|Aut|) with given cycle types; trivial types may be dropped"""
    mus = tuple(sorted(tuple(sorted(m, reverse=True)) for m in mus if any(x > 1 for x in m)))
    if any(sum(m) != n for m in mus): raise ValueError
    if len(mus) < 2: return Fraction(1 if n == 1 else 0)
    return Fraction(Tcon(n, mus), factorial(n))
