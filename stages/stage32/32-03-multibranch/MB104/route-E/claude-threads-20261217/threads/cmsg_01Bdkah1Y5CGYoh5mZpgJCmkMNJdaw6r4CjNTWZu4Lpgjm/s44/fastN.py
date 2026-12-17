import sys
sys.path.insert(0,'/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk2MthacCXKy1EtabLLU2Qv8/s43')
sys.setrecursionlimit(100000)
from symcount import chi,csize,parts,typ,ttyp
from functools import lru_cache
from fractions import Fraction
from math import factorial,comb
from collections import Counter
from itertools import product
@lru_cache(None)
def P(n): return list(parts(n))
@lru_cache(None)
def Ndis(n,mus):
    # number of tuples (as count, not /n!) with product 1
    if n==0: return 1
    s=Fraction(0)
    k=len(mus)
    for lam in P(n):
        d=chi(lam,(1,)*n)
        pr=1
        for mu in mus:
            c=chi(lam,mu)
            if c==0: pr=0;break
            pr*=c
        if pr: s+=Fraction(pr,d**(k-2))
    t=1
    for mu in mus: t*=csize(n,mu)
    r=s*t/factorial(n);assert r.denominator==1;return int(r)
@lru_cache(None)
def splits_by_size(mu):
    c=Counter(mu);keys=sorted(c)
    out={}
    for take in product(*[range(c[k]+1) for k in keys]):
        a=[];b=[]
        for k,t in zip(keys,take): a+=[k]*t;b+=[k]*(c[k]-t)
        A=tuple(sorted(a,reverse=True));B=tuple(sorted(b,reverse=True))
        out.setdefault(sum(A),[]).append((A,B))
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
            t-=comb(n-1,a-1)*Ncon(a,A)*Ndis(n-a,B)
    return t
def H(p,mus):
    mus=tuple(sorted(x for x in mus if any(e>1 for e in x)))
    v=Ncon(p,mus);assert v%factorial(p)==0;return v//factorial(p)
def s_alt(p,a,r):
    m=(p-1)//2
    e,o_=(a,r) if a%2==0 else (r,a)
    return H(p,(typ(p,m),typ(p,o_),ttyp(p,e),ttyp(p,e)))
def s_adj(p,a,r):
    m=(p-1)//2;o=typ(p,m)
    return H(p,(o,o,o,typ(p,r),typ(p,a)))
if __name__=='__main__':
    import time
    p=int(sys.argv[1]);which=sys.argv[2];m=(p-1)//2
    al=list(map(int,sys.argv[3:])) or range(1,(m+1)//2+1)
    for a in al:
        r=m-a;t=time.time()
        if which in('alt','both'): print(p,a,r,'salt',s_alt(p,a,r),round(time.time()-t),flush=True)
        if which in('adj','both'): print(p,a,r,'sadj',s_adj(p,a,r),round(time.time()-t),flush=True)
