import sys
from functools import lru_cache
from math import factorial
from fractions import Fraction
from collections import Counter
sys.setrecursionlimit(10000)
def partitions(n,m=None):
    if m is None: m=n
    if n==0: yield (); return
    for k in range(min(n,m),0,-1):
        for r in partitions(n-k,k): yield (k,)+r
@lru_cache(maxsize=None)
def chi(lam,mu):
    # Murnaghan-Nakayama via beta-sets
    if not mu: return 1 if sum(lam)==0 else 0
    r=mu[0]; rest=mu[1:]
    L=len(lam); beta=[lam[i]+L-1-i for i in range(L)]
    s=set(beta); tot=0
    for b in beta:
        if b-r>=0 and (b-r) not in s:
            # sign = (-1)^{#beta strictly between b-r and b}
            ht=sum(1 for x in beta if b-r<x<b)
            nb=sorted([x for x in beta if x!=b]+[b-r],reverse=True)
            Ln=len(nb); nl=tuple(x for x in (nb[i]-(Ln-1-i) for i in range(Ln)) if x>0)
            tot+=(-1)**ht*chi(nl,rest)
    return tot
def csize(n,t):
    c=Counter(t); d=1
    for l,k in c.items(): d*=l**k*factorial(k)
    return factorial(n)//d
def count(t1,t2,t3):
    n=sum(t1); assert sum(t2)==n==sum(t3)
    S=Fraction(0)
    for lam in partitions(n):
        d=chi(lam,tuple([1]*n)) if n<=12 else None
        if d is None:
            # hook length formula
            from math import prod
            lamc=[sum(1 for x in lam if x>j) for j in range(lam[0])]
            h=prod(lam[i]-j+lamc[j]-i-1 for i in range(len(lam)) for j in range(lam[i]))
            d=factorial(n)//h
        S+=Fraction(chi(lam,t1)*chi(lam,t2)*chi(lam,t3),d)
    N=S*csize(n,t1)*csize(n,t2)*csize(n,t3)/factorial(n)
    return N/factorial(n)
def T(s): return tuple(sorted(map(int,s.split(',')),reverse=True))
if __name__=="__main__":
    print(count(T(sys.argv[1]),T(sys.argv[2]),T(sys.argv[3])))
