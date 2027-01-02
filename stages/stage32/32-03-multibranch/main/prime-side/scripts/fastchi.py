# all-partition character vectors via iterated rim-hook addition (Murnaghan-Nakayama in any part order)
from math import factorial
from collections import Counter
def add_hooks(vec, r, L):
    # vec: dict beads(tuple sorted asc, length L) -> value; add an r-rim hook
    out={}
    for B,v in vec.items():
        S=set(B)
        for idx,b in enumerate(B):
            nb=b+r
            if nb in S: continue
            # sign = (-1)^{#beads strictly between b and nb}
            between=sum(1 for x in B if b<x<nb)
            NB=tuple(sorted(B[:idx]+B[idx+1:]+(nb,)))
            val=-v if between&1 else v
            out[NB]=out.get(NB,0)+val
    return {k:v for k,v in out.items() if v}
def beads_to_part(B):
    L=len(B); lam=[B[L-1-i]-(L-1-i) for i in range(L)]
    return tuple(x for x in lam if x>0)
def chivec(p, mu, L=None):
    # returns dict partition -> chi_lambda(mu)
    if L is None: L=p
    vec={tuple(range(L)):1}
    for r in sorted(mu):      # small parts first keeps dicts small early
        vec=add_hooks(vec,r,L)
    return {beads_to_part(B):v for B,v in vec.items()}
def csize(mu):
    n=sum(mu); c=Counter(mu); d=1
    for a,m in c.items(): d*=a**m*factorial(m)
    return factorial(n)//d
_cache={}; _idx={}
def getvec(p,mu):
    key=(p,tuple(sorted(mu,reverse=True)))
    if p not in _idx:
        f=chivec(p,(1,)*p); order=list(f.keys()); _idx[p]=(order,{l:i for i,l in enumerate(order)})
        _cache[(p,(1,)*p)]=[f[l] for l in order]
    if key not in _cache:
        order,pos=_idx[p]; v=chivec(p,mu); arr=[0]*len(order)
        for l,x in v.items(): arr[pos[l]]=x
        _cache[key]=arr
    return _cache[key]
def ntot(p, data):
    # number of tuples with product 1 / p!  (exact Fraction)
    from fractions import Fraction
    f=getvec(p,(1,)*p)
    vs=[getvec(p,mu) for mu in data]
    cs=[csize(mu) for mu in data]
    r=len(data); tot=0
    for i,fl in enumerate(f):
        pr=1
        for v,c in zip(vs,cs):
            x=v[i]
            if x==0: pr=0; break
            q,rem=divmod(c*x,fl); assert rem==0
            pr*=q
        if pr: tot+=pr*fl*fl
    return Fraction(tot, factorial(p)**2)
