#!/usr/bin/env python3
"""Residual polynomial factorization over residue field (F_l or F_{l^2}=F_l[i]),
for the wild2-finish targets. Reuses wild2 parse_newton/residual as data-reading
code. Factorization: squarefree decomposition (with p-th root extraction),
distinct-degree factorization, Cantor-Zassenhaus equal-degree splitting.
Output: per Newton segment, distinct irreducible residual factor degrees with
multiplicities, e.g. [(1,36)] means R=(linear)^36, [(45,1)] irreducible deg45.
"""
import os, sys, random
sys.path.insert(0, os.path.expanduser(
    '~/workspace/goals/stage32-03-middle-verification/agent_notes/'
    'hstrat-q16-gcd-20261222/wild2'))
from parse_newton import parse_poly, newton
from residual import FF, residual_poly, ptrim, pdeg, pdivmod, pgcd, pderiv

BASE = os.path.expanduser('~/workspace/stage32-work/stages/stage32/'
                          '32-03-multibranch/MB104/route-E')
WILD2 = os.path.expanduser('~/workspace/goals/stage32-03-middle-verification/'
                           'agent_notes/hstrat-q16-gcd-20261222/wild2')
FILES = {
 '021333': f'{BASE}/e48/deg7/polys/poly7_021333_w2.gp',
 '121233': f'{BASE}/e48/deg7/polys/poly7_121233_w2_g168.gp',
 '111333': f'{WILD2}/poly7_111333_quotient_a2sum.gp',
 '022233_368': os.path.expanduser(
   '~/workspace/goals/stage32-03-middle-verification/agent_notes/'
   'hstrat-w2-measure-20261220/stageD/poly7_022233_quotient_s.gp'),
}

def pmul(F, A, B):
    if not A or not B: return []
    C = [(0,0)]*(len(A)+len(B)-1)
    for i,a in enumerate(A):
        if F.iszero(a): continue
        for j,b in enumerate(B):
            if F.iszero(b): continue
            C[i+j] = F.add(C[i+j], F.mul(a,b))
    return ptrim(F,C)

def pmod(F, A, M):
    return pdivmod(F, A, M)[1]

def ppowmod(F, A, e, M):
    R = [(1,0)]; A = pmod(F,A,M)
    while e:
        if e & 1: R = pmod(F, pmul(F,R,A), M)
        A = pmod(F, pmul(F,A,A), M); e >>= 1
    return R

def psub(F, A, B):
    n = max(len(A), len(B)); C = [(0,0)]*n
    for i in range(n):
        a = A[i] if i < len(A) else (0,0)
        b = B[i] if i < len(B) else (0,0)
        C[i] = F.sub(a,b)
    return ptrim(F,C)

def monic(F, A):
    if not A: return A
    inv = F.inv(A[-1])
    return [F.mul(c,inv) for c in A]

def pth_root(F, A):
    """A is a p-th power in F[x] (F perfect): coefficients at multiples of p,
    each coefficient raised to q/p... inverse Frobenius on F_{p^2}: a->a^p
    is conjugation; p-th root of coeff c is c^p (since c^{p^2}=c). For F_p, c."""
    p = F.p; out = []
    for i,c in enumerate(A):
        if i % p == 0:
            if F.quad:
                # (a+bi)^p = a - bi for p odd inert (i^p=-i); p=2,3,7 here quad only odd
                out.append((c[0] % p, (-c[1]) % p))
            else:
                out.append(c)
        else:
            assert F.iszero(c), 'not a p-th power'
    return ptrim(F,out)

def squarefree_part(F, A):
    """Return squarefree kernel: product of distinct irreducible factors."""
    A = monic(F,A)
    if pdeg(A) <= 0: return A
    d = pderiv(F,A)
    if not d:  # A = B^p
        return squarefree_part(F, pth_root(F,A))
    g = pgcd(F,A,d)
    w = pdivmod(F,A,g)[0]
    # distinct factors in g not in w come from p-power part
    # kernel = w * kernel(g / gcd(g, w^inf)) ; use recursion on g with w removed
    gg = g
    while True:
        h = pgcd(F,gg,w)
        if pdeg(h) <= 0: break
        gg = pdivmod(F,gg,h)[0]
    if pdeg(gg) <= 0:
        return w
    # gg is a p-th power times factors already... standard: gg = (something)^p
    rest = squarefree_part(F, gg)
    # merge rest factors not dividing w
    h = pgcd(F,rest,w)
    if pdeg(h) > 0:
        rest = pdivmod(F,rest,h)[0]
    return monic(F, pmul(F,w,rest))

def ddf(F, A):
    """A squarefree. Return list of (degree d, product of irreducibles of deg d)."""
    q = F.p*F.p if F.quad else F.p
    out = []; rem = A; x = [(0,0),(1,0)]
    h = x[:]; d = 1
    while pdeg(rem) >= 2*d:
        h = ppowmod(F,h,q,rem)          # x^{q^d} mod rem
        g = pgcd(F, rem, psub(F,h,x))
        if pdeg(g) > 0:
            out.append((d,g))
            rem = pdivmod(F,rem,g)[0]
            h = pmod(F,h,rem) if pdeg(rem) > 0 else h
        d += 1
    if pdeg(rem) > 0:
        out.append((pdeg(rem), rem))
    return out

def edf(F, A, d, rng):
    """A = product of distinct irreducibles all of degree d. Split them."""
    if pdeg(A) == d: return [A]
    q = F.p*F.p if F.quad else F.p
    n = pdeg(A)
    while True:
        a = [ (rng.randrange(F.p), rng.randrange(F.p) if F.quad else 0)
              for _ in range(n) ]
        a = ptrim(F,a)
        if pdeg(a) < 1: continue
        g = pgcd(F,A,a)
        if 0 < pdeg(g) < n:
            return edf(F,g,d,rng) + edf(F,pdivmod(F,A,g)[0],d,rng)
        if q % 2 == 1:
            b = ppowmod(F,a,(q**d-1)//2,A)
            b = psub(F,b,[(1,0)])
        else:
            # trace map for q=2
            b = a[:]; t = a[:]
            for _ in range(d-1):
                t = ppowmod(F,t,q,A)
                # add
                m = max(len(b),len(t)); C=[(0,0)]*m
                for i in range(m):
                    u = b[i] if i<len(b) else (0,0)
                    v = t[i] if i<len(t) else (0,0)
                    C[i] = F.add(u,v)
                b = ptrim(F,C)
        g = pgcd(F,A,b)
        if 0 < pdeg(g) < n:
            return edf(F,g,d,rng) + edf(F,pdivmod(F,A,g)[0],d,rng)

def factor_residual(F, R):
    """Return sorted list of (irreducible degree, multiplicity)."""
    R = monic(F,R)
    if pdeg(R) <= 0: return []
    rng = random.Random(20261222)
    kern = squarefree_part(F,R)
    facs = []
    for d, chunk in ddf(F,kern):
        facs += edf(F,chunk,d,rng)
    out = []
    rem = R
    for f in facs:
        m = 0
        while True:
            qq, rr = pdivmod(F,rem,f)
            if rr: break
            rem = qq; m += 1
        assert m >= 1
        out.append((pdeg(f), m))
    assert pdeg(rem) == 0, (pdeg(rem), out)
    return sorted(out)

def analyze(name, primes):
    coeffs = parse_poly(open(FILES[name]).read())
    print(f'== {name} deg={len(coeffs)-1}')
    for l, pr in primes:
        segs,_ = newton(coeffs,l,pr)
        parts = []
        for seg in segs:
            length,slope,x1,y1 = seg
            F,R = residual_poly(coeffs,l,pr,seg)
            fac = factor_residual(F,R)
            parts.append(f'len{length} slope{slope} Rfac{fac}')
        tag = f'l={l}' + (f' pi={pr}' if pr else '')
        print(' ',tag,'; '.join(parts), flush=True)

if __name__ == '__main__':
    analyze('021333', [(3,None),(2,None)])
    analyze('121233', [(3,None),(2,None)])
    analyze('111333', [(2,None),(3,None),(5,(2,-1)),(7,None)])
    analyze('022233_368', [(5,(2,-1)),(3,None),(2,None),(7,None)])
