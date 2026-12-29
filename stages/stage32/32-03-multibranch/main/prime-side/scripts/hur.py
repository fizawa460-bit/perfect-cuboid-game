import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# Connected Hurwitz numbers in S_n (genus determined by data), via Frobenius + block recursion.
import sys
from functools import lru_cache
from math import factorial, comb
from fractions import Fraction
from collections import Counter
sys.setrecursionlimit(10000)

def parts(n, mx=None):
    if mx is None: mx = n
    if n == 0:
        yield (); return
    for k in range(min(n, mx), 0, -1):
        for r in parts(n-k, k): yield (k,)+r

@lru_cache(None)
def allparts(n): return tuple(parts(n))

@lru_cache(None)
def chi(lam, mu):
    # Murnaghan-Nakayama; lam partition (tuple desc), mu tuple of parts (desc)
    if not mu:
        return 1 if sum(lam)==0 else 0
    r = mu[0]; rest = mu[1:]
    L = len(lam)
    beta = [lam[i] + (L-1-i) for i in range(L)]
    bs = set(beta); tot = 0
    for b in beta:
        nb = b - r
        if nb < 0 or nb in bs: continue
        sgn = sum(1 for x in beta if nb < x < b)
        newb = sorted([x for x in beta if x != b] + [nb], reverse=True)
        Ln = len(newb)
        nl = tuple(x for x in (newb[i] - (Ln-1-i) for i in range(Ln)) if x > 0)
        tot += (-1)**sgn * chi(nl, rest)
    return tot

def csize(lam):
    n = sum(lam); c = Counter(lam); d = 1
    for a, m in c.items(): d *= a**m * factorial(m)
    return factorial(n)//d

def ind(lam): return sum(lam) - len(lam)

@lru_cache(None)
def Tup(data):
    # number of tuples (g_1..g_r), g_i in class data[i], product 1, in S_n
    n = sum(data[0]); r = len(data)
    if n == 0: return 1
    s = Fraction(0)
    for lam in allparts(n):
        d = chi(lam, (1,)*n) if n>0 else 1
        pr = Fraction(1)
        for mu in data:
            pr *= chi(lam, mu)
            if pr == 0: break
        if pr: s += pr / Fraction(d)**(r-2)
    tot = Fraction(1)
    for mu in data: tot *= csize(mu)
    v = s*tot/factorial(n)
    assert v.denominator == 1
    return int(v)

def submultisets(lam, k):
    c = sorted(Counter(lam).items(), reverse=True)
    out = []
    def rec(i, rem, cur):
        if i == len(c):
            if rem == 0: out.append(tuple(cur))
            return
        a, m = c[i]
        for t in range(min(m, rem//a), -1, -1):
            rec(i+1, rem - t*a, cur + [a]*t)
    rec(0, k, [])
    return out

def minus(lam, mu):
    c = Counter(lam); c.subtract(Counter(mu))
    return tuple(sorted(c.elements(), reverse=True))

@lru_cache(None)
def Trans(data):
    # number of transitive tuples
    n = sum(data[0])
    if n == 1: return 1
    tot = Tup(data)
    if tot == 0: return 0
    r = len(data)
    for k in range(1, n):
        cnt = comb(n-1, k-1)
        # enumerate sub-data
        def rec(i, cur, indsum):
            nonlocal tot
            if i == r:
                if indsum < 2*k-2 or (indsum % 2): return
                t = Trans(tuple(cur))
                if t == 0: return
                rest = tuple(minus(data[j], cur[j]) for j in range(r))
                tot -= cnt * t * Tup(rest)
                return
            for mu in submultisets(data[i], k):
                rec(i+1, cur+[mu], indsum + ind(mu))
        rec(0, [], 0)
    return tot

def H(data):
    """connected Hurwitz number = #transitive tuples / n! (for trivial centralizer)"""
    data = tuple(tuple(sorted(d, reverse=True)) for d in data)
    # drop trivial classes
    n = sum(data[0])
    data = tuple(d for d in data if d != (1,)*n) or ((1,)*n,)
    if len(data) < 2:
        return 1 if n==1 else 0
    t = Trans(data)
    assert t % factorial(n) == 0, (data, t)
    return t // factorial(n)

def tk(p, k): return (2,)*k + (1,)*(p-2*k)

if __name__ == "__main__":
    # tests from records: p=5 0211-like? use E50: p=7 types counts 784(022233), 3080(112233), 672(111333)
    for T in [(0,2,2,2,3,3),(1,1,2,2,3,3),(1,1,1,3,3,3),(1,2,1,2,3,3)]:
        print(7, T, H([tk(7,k) for k in T]))
    print(5,(2,2,2,1,1,0), H([tk(5,k) for k in (2,2,2,1,1,0)]))
    print(5,(2,2,1,1,1,1), H([tk(5,k) for k in (2,2,1,1,1,1)]))
