# exact count of transitive tuples (g1..g4) in S_n, given cycle types, product=1; Nielsen class size = T/n!
from functools import lru_cache
from fractions import Fraction
from math import factorial
from itertools import product
from collections import Counter
def partitions(n,mx=None):
    if mx is None: mx=n
    if n==0: yield (); return
    for k in range(min(n,mx),0,-1):
        for r in partitions(n-k,k): yield (k,)+r
@lru_cache(None)
def mn(lam,mu):
    # character chi^lam at class mu via Murnaghan-Nakayama using beta-sets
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
def csize(mu):
    n=sum(mu); c=Counter(mu); d=1
    for k,v in c.items(): d*=k**v*factorial(v)
    return factorial(n)//d
@lru_cache(None)
def A(types):
    n=sum(types[0])
    if n==0: return 1
    s=Fraction(0)
    for lam in partitions(n):
        d=mn(lam,tuple([1]*n)); pr=Fraction(1)
        for t in types: pr*=mn(lam,t)
        s+=pr/Fraction(d)**(len(types)-2)
    out=s*Fraction(1)
    for t in types: out*=csize(t)
    out/=factorial(n)
    assert out.denominator==1
    return int(out)
def subms(t):
    c=Counter(t); keys=sorted(c)
    for ch in product(*[range(c[k]+1) for k in keys]):
        sub=[];rest=[]
        for k,x in zip(keys,ch): sub+= [k]*x; rest+=[k]*(c[k]-x)
        yield tuple(sorted(sub,reverse=True)),tuple(sorted(rest,reverse=True))
def binom(n,k): return factorial(n)//(factorial(k)*factorial(n-k))
@lru_cache(None)
def T(types):
    n=sum(types[0]); tot=A(types)
    opts=[list(subms(t)) for t in types]
    for s in range(1,n):
        for combo in product(*[[o for o in op if sum(o[0])==s] for op in opts]):
            mu=tuple(c[0] for c in combo); rest=tuple(c[1] for c in combo)
            tot-=binom(n-1,s-1)*T(mu)*A(rest)
    return tot
def cls(t): return tuple(sorted(t,reverse=True))
if __name__=="__main__":
    import sys
    p=int(sys.argv[1]); a=int(sys.argv[2]); m=(p-1)//2; b=m-a; k=m//2
    c0=cls([4]*k+[1]); c1=cls([2]*a+[1]*(p-2*a)); c2=cls([2]*b+[1]*(p-2*b))
    t=T((c0,c0,c1,c2)); print("neg-fixed",p,a,b,t, t/factorial(p))
