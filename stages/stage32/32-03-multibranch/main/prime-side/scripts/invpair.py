# S(p,c) = sum over additive products lambda of two (2^c,1) involutions of M(C,C,lambda)*F(lambda), via path profiles.
from math import factorial, comb
from fractions import Fraction
from functools import lru_cache
import sys
def S(p,c):
    ell=p-2*c
    # enumerate multisets of path sizes q>=1 with count ell and sum p: use DP over q generating weight q^mu/mu! and track E parity count
    # weight per profile: (ell-1)! * prod q^{mu_q}/mu_q! * C(E,E/2)/2^E
    # DP state: (number of parts used, sum used, E) -> sum of prod q^mu/mu!
    from collections import defaultdict
    dp={(0,0,0):Fraction(1)}
    for q in range(1,p+1):
        nd=defaultdict(Fraction)
        for (n,s,E),w in dp.items():
            mu=0; term=Fraction(1)
            while n+mu<=ell and s+q*mu<=p:
                nd[(n+mu,s+q*mu,E+(mu if q%2==0 else 0))]+=w*term
                mu+=1; term=term*q/mu
        dp=nd
    tot=Fraction(0)
    for (n,s,E),w in dp.items():
        if n==ell and s==p and E%2==0: tot+=w*Fraction(comb(E,E//2),2**E)
    return tot*factorial(ell-1)
def F(p,c): return Fraction(factorial(p-c-1),factorial(c)*factorial(p-2*c))
if __name__=='__main__':
    for p in [int(x) for x in sys.argv[1:]]:
        m=(p-1)//2; worst=None
        for c in range(1,m):
            r=S(p,c)/F(p,c)
            if worst is None or r<worst[0]: worst=(r,c)
        print(p,'min S/F',float(worst[0]),'at c',worst[1],flush=True)
def S2(p,b,c):
    # two involutions with b and c transpositions, additive product (linear forest), sum of M*F(lambda)
    from collections import defaultdict
    ell=p-b-c
    if ell<1: return Fraction(0)
    dp={(0,0,0):Fraction(1)}
    for q in range(1,p+1):
        nd=defaultdict(Fraction)
        for (n,s,E),w in dp.items():
            mu=0; term=Fraction(1)
            while n+mu<=ell and s+q*mu<=p:
                nd[(n+mu,s+q*mu,E+(mu if q%2==0 else 0))]+=w*term
                mu+=1; term=term*q/mu
        dp=nd
    tot=Fraction(0); d=b-c
    for (n,s,E),w in dp.items():
        if n==ell and s==p and (E+d)%2==0 and abs(d)<=E:
            tot+=w*Fraction(comb(E,(E+d)//2),2**E)
    return tot*factorial(ell-1)
