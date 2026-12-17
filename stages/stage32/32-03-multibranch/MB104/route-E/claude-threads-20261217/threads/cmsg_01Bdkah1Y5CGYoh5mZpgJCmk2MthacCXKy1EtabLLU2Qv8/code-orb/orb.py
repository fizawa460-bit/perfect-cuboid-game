import sys
from fractions import Fraction
from functools import lru_cache
from math import factorial
sys.setrecursionlimit(10000)
def partitions(n,mx=None):
    if mx is None: mx=n
    if n==0: yield (); return
    for k in range(min(n,mx),0,-1):
        for r in partitions(n-k,k): yield (k,)+r
@lru_cache(None)
def mn(lam,mu):
    # chi^lam at cycle type mu (tuple), MN rule via beta set
    if not mu: return 1 if sum(lam)==0 else 0
    k=mu[0]; rest=mu[1:]
    L=len(lam); beta=[lam[i]+L-1-i for i in range(L)]
    bs=set(beta); tot=0
    for b in beta:
        if b-k>=0 and (b-k) not in bs:
            sign=(-1)**sum(1 for c in beta if b-k<c<b)
            nb=sorted([c for c in beta if c!=b]+[b-k],reverse=True)
            L2=len(nb); nl=tuple(x for x in (nb[i]-(L2-1-i) for i in range(L2)) if x>0)
            tot+=sign*mn(nl,rest)
    return tot
def csize(n,mu):
    from collections import Counter
    c=Counter(mu); den=1
    for k,m in c.items(): den*=k**m*factorial(m)
    return factorial(n)//den
def types(n,allowed):
    def rec(n,mx):
        if n==0: yield (); return
        for k in allowed:
            if k<=min(n,mx):
                for r in rec(n-k,k): yield (k,)+r
    return list(rec(n,max(allowed)))
def H(n,with_t=True):
    A2=types(n,[2,1]); A4=types(n,[4,2,1])
    tot=Fraction(0)
    for lam in partitions(n):
        dim=mn(lam,tuple([1]*n))
        A=sum(csize(n,mu)*mn(lam,mu) for mu in A2)
        B=sum(csize(n,mu)*mn(lam,mu) for mu in A4)
        if with_t:
            if n<2: return Fraction(0)
            tm=tuple([2]+[1]*(n-2)); T=csize(n,tm)*mn(lam,tm)
            tot+=Fraction(A*B*B*T, dim**2)
        else:
            tot+=Fraction(A*B*B, dim)
    return tot/factorial(n)/factorial(n)
N=int(sys.argv[1])
U=[Fraction(1)]+[H(n,False) for n in range(1,N+1)]
Ht=[Fraction(0)]+[H(n,True) for n in range(1,N+1)]
# Ht = U * C
C=[Fraction(0)]*(N+1)
for n in range(1,N+1):
    C[n]=Ht[n]-sum(U[k]*C[n-k] for k in range(1,n))
def chi(n): return 0 if n%2==0 else (1 if n%4==1 else -1)
def s(d): return sum(chi(d//e)*e*e for e in range(1,d+1) if d%e==0)
for n in range(1,N+1):
    print(n,"U",U[n],"C",C[n], "d*s/6", Fraction(n*s(n),6) if n%2 else "-",flush=True)
