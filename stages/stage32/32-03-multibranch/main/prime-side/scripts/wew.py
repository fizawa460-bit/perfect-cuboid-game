import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
# NOTE: the first version below (t_lb / t_exact_old with the gcd(s,h) symmetry correction) failed the degeneration
# check at p=11,13; the corrected count is t_new = (r-1)!/|Aut L| at the end of this file, and t_exact/B_exact now use it.
# Wewers-count (JAMS 2003 Cor 4.8) for bad covers of 3-point degree-p genus-0 types: B = prod_j t(L_j),
# t(L) = gcd(p-1,r-1) * sum_tails gcd(s_T,h)/s_T ; generic lower value t_lb = d*(r-2)!/|Aut L|.
import sys
from math import gcd, factorial
from fractions import Fraction
from collections import Counter
from hur import H, allparts, ind
def autl(L):
    a=1
    for v,c in Counter(L).items(): a*=factorial(c)
    return a
def t_lb(p,L):
    r=len(L); d=gcd(p-1,r-1)
    return Fraction(d*factorial(r-2),autl(L))
def three_point_types(p):
    P=[L for L in allparts(p) if p not in L and L!=(1,)*p]
    for i,a in enumerate(P):
        for j in range(i,len(P)):
            b=P[j]
            for k in range(j,len(P)):
                c=P[k]
                if ind(a)+ind(b)+ind(c)==2*p-2: yield (a,b,c)
if __name__=="__main__":
    p=int(sys.argv[1]); bad=0; n=0; tight=0
    for tau in three_point_types(p):
        N=H(tau)
        if N==0: continue
        B=1
        for L in tau: B*=t_lb(p,L)
        n+=1
        if B>N: bad+=1; print('VIOLATION',tau,'B_lb',B,'N',N)
        if B==N: tight+=1
    print('p',p,'types',n,'violations',bad,'B_lb==N',tight)

# ---- exact t(L) with tail symmetries (Burnside over Aut L) ----
from math import comb
from functools import lru_cache
def _phi(n):
    r=n; m=n; q=2
    while q*q<=m:
        if m%q==0:
            while m%q==0: m//=q
            r-=r//q
        q+=1
    if m>1: r-=r//m
    return r
def _mu(n):
    res=1; q=2
    while q*q<=n:
        if n%q==0:
            n//=q
            if n%q==0: return 0
            res=-res
        q+=1
    if n>1: res=-res
    return res
def n_rot(L,s):
    """number of sigma in Aut L of rotation type of order s (all cycles length s, at most one fixed point)"""
    C=Counter(L); tot=0
    # no centre
    ok=all(c%s==0 for c in C.values())
    if ok:
        v=1
        for c in C.values(): v*=factorial(c)//(s**(c//s)*factorial(c//s))
        tot+=v
    # centre in class w
    for w,cw in C.items():
        if (cw-1)%s: continue
        if any(c%s for ww,c in C.items() if ww!=w): continue
        v=cw*factorial(cw-1)//(s**((cw-1)//s)*factorial((cw-1)//s))
        for ww,c in C.items():
            if ww!=w: v*=factorial(c)//(s**(c//s)*factorial(c//s))
        tot+=v
    return tot
@lru_cache(None)
def t_exact(p,L):
    r=len(L); d=gcd(p-1,r-1); h=(r-1)//d
    X=factorial(r-2)
    Ns={1:X}
    for s in range(2,r+1):
        K=r//s
        n=n_rot(L,s)
        if n: Ns[s]=n*factorial(K-1)*s**(K-1)
    E={}
    for S in Ns:
        E[S]=sum(_mu(s2//S)*Ns[s2] for s2 in Ns if s2%S==0)
    tot=sum(E[S]*gcd(S,h) for S in E)
    v=Fraction(d*tot,autl(L))
    return v
def B_exact(p,tau):
    b=Fraction(1)
    for L in tau: b*=t_exact(p,L)
    return b

# ---- corrected count (2026-12-29 late): t(L) = (r-1)!/|Aut L|, independent of tail symmetries ----
@lru_cache(None)
def t_new(p,L):
    return Fraction(factorial(len(L)-1),autl(L))
t_exact_old=t_exact
def t_exact(p,L): return t_new(p,L)
def B_exact(p,tau):
    b=Fraction(1)
    for L in tau: b*=t_new(p,L)
    return b
