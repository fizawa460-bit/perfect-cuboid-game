# direct hook sums for s_neg: S = H/U - (V/U)(B'/U); determine orientation signs of L by matching known s_neg
from fractions import Fraction as F
import sys

def parts(n, mx=None):
    if mx is None: mx=n
    if n==0: yield (); return
    for k in range(min(n,mx),0,-1):
        for r in parts(n-k,k): yield (k,)+r
def data(lam):
    n=len(lam); NB=4*((n+3)//4)+4
    beta=[ (lam[i] if i<n else 0)+NB-1-i for i in range(NB)]
    bs=set(beta); mx=max(beta)
    # hooks
    ho=1;h4=1;
    gaps=[g for g in range(mx) if g not in bs]
    for x in beta:
        for g in gaps:
            if g<x:
                h=x-g
                if h%2: ho*=h
                elif h%4==0: h4*=h
    # 4-core size via runner counts
    cnt=[sum(1 for x in beta if x%4==r) for r in range(4)]
    # sgn2 by sliding
    b=[0]*(mx+1)
    for x in beta: b[x]=1
    sg=1; moved=True
    while moved:
        moved=False
        for x in range(2,mx+1):
            if b[x] and not b[x-2]:
                if b[x-1]: sg=-sg
                b[x]=0;b[x-2]=1;moved=True
    # 2-quotient sizes
    nu=[]
    for r in range(2):
        lev=sorted(x//2 for x in beta if x%2==r)
        nu.append(sum(lev)-sum(range(len(lev))))
    c=sum(j-i for i,l in enumerate(lam) for j in range(l))
    # 4-core
    b4=[0]*(mx+1)
    for x in beta: b4[x]=1
    moved=True
    while moved:
        moved=False
        for x in range(4,mx+1):
            if b4[x] and not b4[x-4]: b4[x]=0;b4[x-4]=1;moved=True
    core=tuple(sorted([x-(NB-1-i) for i,x in enumerate(sorted([y for y in range(mx+1) if b4[y]],reverse=True))],reverse=True))
    core=tuple(v for v in core if v>0)
    return ho,h4,sg,nu,c,core
