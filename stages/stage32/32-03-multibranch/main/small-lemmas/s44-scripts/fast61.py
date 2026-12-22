# memory-light s_alt: restrict to 2-core of o-subprofile, mod-prime ints, bounded chi cache
import sys
sys.setrecursionlimit(100000)
from functools import lru_cache
from math import factorial,comb
from collections import Counter
from itertools import product
PR=int(sys.argv[1]) if len(sys.argv)>1 else 2305843009213693951
def parts(n,mx=None):
    if mx is None: mx=n
    if n==0: yield (); return
    for k in range(min(n,mx),0,-1):
        for r in parts(n-k,k): yield (k,)+r
def core2(lam):
    L=len(lam)+(len(lam)%2)
    l=list(lam)+[0]*(L-len(lam))
    e=sum(1 for i in range(L) if (l[i]+L-1-i)%2==0)
    return e-(L-e)
@lru_cache(64)
def P(n,c):
    return [lam for lam in parts(n) if core2(lam)==c]
@lru_cache(maxsize=3_000_000)
def chi(lam,mu):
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
def dim(lam):
    n=sum(lam);conj=[sum(1 for x in lam if x>j) for j in range(lam[0])] if lam else []
    h=1
    for i,r in enumerate(lam):
        for j in range(r): h*=(r-j-1)+(conj[j]-i-1)+1
    return factorial(n)//h
def csize(n,mu):
    c=Counter(mu);d=1
    for k,v in c.items(): d*=k**v*factorial(v)
    return factorial(n)//d
@lru_cache(None)
def Ndis(n,mus):
    if n==0: return 1
    o=mus[0]  # o-subprofile first
    c=2 if (1 in o) else 0
    if n==1: c=2
    k=len(mus);s=0
    for lam in P(n,c):
        pr=1
        for mu in mus:
            x=chi(lam,mu)
            if x==0: pr=0;break
            pr*=x
        if pr:
            d=dim(lam)%PR
            s=(s+pr%PR*pow(d,-(k-2),PR))%PR
    t=1
    for mu in mus: t*=csize(n,mu)
    return s*(t%PR)%PR*pow(factorial(n)%PR,-1,PR)%PR
@lru_cache(None)
def splits_by_size(mu):
    c=Counter(mu);keys=sorted(c);out={}
    for take in product(*[range(c[k]+1) for k in keys]):
        a=[];b=[]
        for k,t in zip(keys,take): a+=[k]*t;b+=[k]*(c[k]-t)
        out.setdefault(sum(a),[]).append((tuple(sorted(a,reverse=True)),tuple(sorted(b,reverse=True))))
    return out
@lru_cache(None)
def Ncon(n,mus):
    t=Ndis(n,mus)
    sb=[splits_by_size(mu) for mu in mus]
    for a in range(1,n):
        lists=[s.get(a,[]) for s in sb]
        if any(not l for l in lists): continue
        for combo in product(*lists):
            A=tuple(x[0] for x in combo);B=tuple(x[1] for x in combo)
            t=(t-comb(n-1,a-1)*Ncon(a,A)*Ndis(n-a,B))%PR
    return t
def typ(n,k): return tuple(sorted([2]*k+[1]*(n-2*k),reverse=True))
def ttyp(n,a): return tuple(sorted([4]*(a//2)+[2]*((n-1-2*a)//2)+[1],reverse=True))
def s_alt(d):
    m=(d-1)//2;r=m-2
    mus=(typ(d,m),typ(d,r),ttyp(d,2),ttyp(d,2))
    v=Ncon(d,mus);return v*pow(factorial(d)%PR,-1,PR)%PR
if __name__=='__main__':
    import time,resource
    for d in map(int,sys.argv[2:]):
        t=time.time();v=s_alt(d)
        print(d,v,round(time.time()-t),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024,'MB',flush=True)
