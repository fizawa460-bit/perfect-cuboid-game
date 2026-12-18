from fractions import Fraction
from functools import lru_cache
from math import factorial
import sys
def parts(n,m=None):
    if m is None: m=n
    if n==0: yield (); return
    for k in range(min(n,m),0,-1):
        for r in parts(n-k,k): yield (k,)+r
@lru_cache(None)
def dim(l):
    n=sum(l); h=1
    lc=[sum(1 for x in l if x>j) for j in range(l[0])] if l else []
    for i,r in enumerate(l):
        for j in range(r): h*= (r-j-1)+(lc[j]-i-1)+1
    return factorial(n)//h
def rimhooks(l,s):
    # remove rim hooks of size s: use beta numbers
    L=len(l); beta=[l[i]+L-1-i for i in range(L)]; S=set(beta); res=[]
    for b in beta:
        if b-s>=0 and (b-s) not in S:
            nb=sorted([x for x in beta if x!=b]+[b-s],reverse=True)
            sign=(-1)**sum(1 for x in beta if b-s<x<b)
            nl=[nb[i]-(L-1-i) for i in range(L)]; nl=tuple(x for x in nl if x>0)
            res.append((nl,sign))
    return res
@lru_cache(None)
def chi(l,k):
    if k==0: return dim(l)
    return sum(sg*chi(nl,k-1) for nl,sg in rimhooks(l,2))
n=int(sys.argv[1]); T=list(map(int,sys.argv[2:8]))
def csize(k): return factorial(n)//(factorial(n-2*k)*factorial(k)*2**k)
tot=Fraction(0)
for l in parts(n):
    d=dim(l); pr=Fraction(1)
    for t in T: pr*=Fraction(chi(l,t),d)
    tot+=Fraction(d*d,factorial(n))*pr
cnt=tot
for t in T: cnt*=csize(t)
print(T, "tuples/n! =", float(cnt/factorial(n)))
