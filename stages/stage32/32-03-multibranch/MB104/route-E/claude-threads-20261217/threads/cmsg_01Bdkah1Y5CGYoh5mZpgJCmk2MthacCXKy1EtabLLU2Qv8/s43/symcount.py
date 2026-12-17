# s = number of tau-symmetric legs of an opposite class = Hurwitz count of quotient covers h (degree p, 4 points)
import sys
from functools import lru_cache
from fractions import Fraction
from math import factorial
from itertools import product
from collections import Counter
def parts(n,mx=None):
    if mx is None: mx=n
    if n==0: yield (); return
    for k in range(min(n,mx),0,-1):
        for r in parts(n-k,k): yield (k,)+r
@lru_cache(None)
def chi(lam,mu):  # Murnaghan-Nakayama, lam partition tuple, mu cycle tuple (sorted desc)
    if not mu: return 1 if sum(lam)==0 else 0
    k=mu[0];rest=mu[1:]
    L=len(lam);beta=[lam[i]+(L-1-i) for i in range(L)];bs=set(beta);tot=0
    for b in beta:
        if b-k>=0 and (b-k) not in bs:
            sgn=sum(1 for c in beta if b-k<c<b)
            nb=sorted([c for c in beta if c!=b]+[b-k],reverse=True)
            nl=tuple(x for x in (nb[i]-(L-1-i) for i in range(L)) if x>0)
            tot+=(-1)**sgn*chi(nl,rest)
    return tot
def csize(n,mu):
    c=Counter(mu);d=1
    for k,v in c.items(): d*=k**v*factorial(v)
    return factorial(n)//d
@lru_cache(None)
def Ndis(n,mus):
    if n==0: return 1
    s=Fraction(0)
    for lam in parts(n):
        d=chi(lam,tuple([1]*n)) if n<=0 else None
        d=chi(lam,(1,)*n)
        pr=Fraction(1)
        for mu in mus: pr*=chi(lam,mu)
        s+=pr/Fraction(d)**(len(mus)-2)
    t=Fraction(1)
    for mu in mus: t*=csize(n,mu)
    r=s*t/factorial(n);assert r.denominator==1;return int(r)
def subsplits(mu):
    c=Counter(mu);keys=list(c)
    for take in product(*[range(c[k]+1) for k in keys]):
        a=[];b=[]
        for k,t in zip(keys,take): a+= [k]*t; b+=[k]*(c[k]-t)
        yield tuple(sorted(a,reverse=True)),tuple(sorted(b,reverse=True))
@lru_cache(None)
def Ncon(n,mus):
    t=Ndis(n,mus)
    # subtract: component containing point 1 has degree a<n
    from math import comb
    for combo in product(*[list(subsplits(mu)) for mu in mus]):
        A=tuple(x[0] for x in combo);B=tuple(x[1] for x in combo)
        a=sum(A[0])
        if a==0 or a==n: continue
        if any(sum(x)!=a for x in A): continue
        t-=comb(n-1,a-1)*Ncon(a,A)*Ndis(n-a,B)
    return t
def typ(n,k): return tuple(sorted([2]*k+[1]*(n-2*k),reverse=True))
def ttyp(n,a): # (1,4^{a/2},2^{(n-1-2a)/2})
    return tuple(sorted([4]*(a//2)+[2]*((n-1-2*a)//2)+[1],reverse=True))
def s_count(p,k1,km1,r):
    m=(p-1)//2
    if k1%2 or km1%2: return 0
    mus=(typ(p,m),typ(p,r),ttyp(p,k1),ttyp(p,km1))
    v=Ncon(p,mus);assert v%factorial(p)==0;return v//factorial(p)
if __name__=='__main__':
    for p in map(int,sys.argv[1:]):
        m=(p-1)//2;out=[]
        for r in range(m+1):
            for k1 in range(0,2*m-2*r+1):
                km1=2*m-2*r-k1
                if k1>km1: continue
                s=s_count(p,k1,km1,r)
                out.append(((k1,km1,r,r),s))
        print(p,out)
