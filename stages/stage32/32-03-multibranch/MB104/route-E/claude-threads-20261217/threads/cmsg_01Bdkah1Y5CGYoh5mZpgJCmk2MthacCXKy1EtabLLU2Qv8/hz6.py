import sys
from functools import lru_cache
from fractions import Fraction
from math import factorial, comb
from itertools import product
sys.setrecursionlimit(10000)
def partitions(n,mx=None):
    if mx is None: mx=n
    if n==0: yield (); return
    for k in range(min(n,mx),0,-1):
        for r in partitions(n-k,k): yield (k,)+r
@lru_cache(None)
def mn(lam,mu):
    if not mu: return 1 if sum(lam)==0 else 0
    r=mu[0]; rest=mu[1:]
    L=len(lam); beta=[lam[i]+L-1-i for i in range(L)]; bs=set(beta); tot=0
    for b in beta:
        if b-r>=0 and (b-r) not in bs:
            nb=sorted([x for x in beta if x!=b]+[b-r],reverse=True)
            sgn=(-1)**sum(1 for x in beta if b-r<x<b)
            L2=len(nb); nl=tuple(x for x in (nb[i]-(L2-1-i) for i in range(L2)) if x>0)
            tot+=sgn*mn(nl,rest)
    return tot
def cls(n,k): return tuple([2]*k+[1]*(n-2*k))
def csize(n,k): return factorial(n)//(2**k*factorial(k)*factorial(n-2*k))
@lru_cache(None)
def chitab(n):
    lams=list(partitions(n))
    return [(mn(l,cls(n,0)),[mn(l,cls(n,k)) for k in range(n//2+1)]) for l in lams]
@lru_cache(None)
def N(n,ks):
    if n==0: return 1 if all(k==0 for k in ks) else 0
    if any(2*k>n for k in ks): return 0
    if sum(ks)%2: return 0
    s=Fraction(0)
    for d,ch in chitab(n):
        p=Fraction(1)
        for k in ks: p*=ch[k]
        s+=p/d**(len(ks)-2)
    pr=1
    for k in ks: pr*=csize(n,k)
    return s*pr/factorial(n)   # number of tuples with product 1
@lru_cache(None)
def T(n,ks):
    if any(2*k>n for k in ks) or sum(ks)%2: return 0
    if n==1: return 1 if all(k==0 for k in ks) else 0
    if sum(ks)<2*(n-1): return 0
    tot=N(n,ks)
    # subtract: block containing 1 of size m<n
    for m in range(1,n):
        for kp in product(*[range(min(k,m//2)+1) for k in ks]):
            t=T(m,kp)
            if t:
                rest=tuple(a-b for a,b in zip(ks,kp))
                tot-=comb(n-1,m-1)*t*N(n-m,rest)
    return tot
if __name__=="__main__":
    p=int(sys.argv[1]); m=(p-1)//2
    res={}
    for a in product(range(m+1),repeat=4):
        if sum(a)!=2*p-2-2*m: continue
        key=tuple(sorted(a))
        if key in res: continue
        t=T(p,(m,m)+key)
        res[key]=t/factorial(p)
    for k,v in sorted(res.items()): print(k,v)
