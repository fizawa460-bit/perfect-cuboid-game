# Independent recomputation of connected Hurwitz numbers for 6 points:
# profiles 2^m 1 (twice) and 2^k 1^(p-2k) (four times). Characters by domino removal + hook length.
import sys
from functools import lru_cache
from math import factorial, comb
from fractions import Fraction
from itertools import product
def parts(n,mx=None):
    if mx is None: mx=n
    if n==0: yield (); return
    for k in range(min(n,mx),0,-1):
        for r in parts(n-k,k): yield (k,)+r
def hookdim(lam):
    n=sum(lam)
    if n==0: return 1
    conj=[sum(1 for r in lam if r>j) for j in range(lam[0])] if lam else []
    h=1
    for i,r in enumerate(lam):
        for j in range(r): h*=(r-j-1)+(conj[j]-i-1)+1
    return factorial(n)//h
def cells(lam): return {(i,j) for i,r in enumerate(lam) for j in range(r)}
def tolam(S):
    rows={}
    for i,j in S: rows[i]=rows.get(i,0)+1
    return tuple(sorted(rows.values(),reverse=True))
def isyoung(S):
    for (i,j) in S:
        if j>0 and (i,j-1) not in S: return False
        if i>0 and (i-1,j) not in S: return False
    return True
@lru_cache(None)
def chi(lam,k):
    # chi_lam at class 2^k 1^(n-2k): remove k dominoes (rim 2-hooks), sign -1 for vertical
    if k==0: return hookdim(lam)
    S=cells(lam); tot=0
    for (i,j) in S:
        for (di,dj,sg) in ((0,1,1),(1,0,-1)):
            c2=(i+di,j+dj)
            if c2 in S:
                T=S-{(i,j),c2}
                if isyoung(T) and not any((a,b) in T and (a>=i and b>=j and (a,b) not in ((i,j),c2)) for (a,b) in []):
                    # rim condition: removing must leave Young diagram and pair must be on the rim (no cell SE-adjacent remaining)
                    if (i+1,j+1) in S and (i+1,j+1) not in (c2,): pass
                    tot+=sg*chi(tolam(T),k-1)
    return tot
def csz(n,k): return factorial(n)//(2**k*factorial(k)*factorial(n-2*k))
@lru_cache(None)
def Ndis(n,ks):
    if n==0: return 1
    if any(2*k>n for k in ks): return 0
    s=Fraction(0)
    for lam in parts(n):
        d=hookdim(lam); pr=Fraction(1)
        for k in ks: pr*=chi(lam,k)
        s+=pr/Fraction(d)**(len(ks)-2)
    tot=1
    for k in ks: tot*=csz(n,k)
    r=s*tot/factorial(n); assert r.denominator==1; return int(r)
@lru_cache(None)
def Ncon(n,ks):
    if any(2*k>n for k in ks): return 0
    t=Ndis(n,ks)
    for a in range(1,n):
        for kp in product(*[range(0,min(k,a//2)+1) for k in ks]):
            rest=tuple(x-y for x,y in zip(ks,kp))
            if any(2*r>n-a for r in rest): continue
            c=Ncon(a,kp)
            if c: t-=comb(n-1,a-1)*c*Ndis(n-a,rest)
    return t
if __name__=='__main__':
    for p in map(int,sys.argv[1:]):
        m=(p-1)//2; res={}
        for a in product(range(m+1),repeat=4):
            if sum(a)!=p-1: continue
            key=tuple(sorted(a))
            if key in res: continue
            v=Ncon(p,(m,m)+key); assert v%factorial(p)==0; res[key]=v//factorial(p)
        vals=list(res.values())
        dup=[(v,[k for k in res if res[k]==v]) for v in set(vals) if vals.count(v)>1]
        print('p',p,'multisets',len(res),'coincidences',dup)
        if p<=11: print(sorted(res.items()))
