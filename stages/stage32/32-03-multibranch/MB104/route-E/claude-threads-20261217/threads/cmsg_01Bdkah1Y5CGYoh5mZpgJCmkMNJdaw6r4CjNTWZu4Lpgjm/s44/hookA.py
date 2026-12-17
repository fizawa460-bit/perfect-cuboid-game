from fractions import Fraction as F
from math import comb, factorial as fac
import sys
def polymul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def hooks(n,cyc):  # cyc: list of cycle lengths; returns chi_j, j=0..n-1, for hook (n-j,1^j)
    P=[1]
    for l in cyc:
        t=[0]*(l+1); t[0]=1; t[l]=-((-1)**l); P=polymul(P,t)
    # divide by (1+t)
    q=[0]*(len(P)-1); r=P[:]
    for d in range(len(P)-1,0,-1):
        q[d-1]=r[d]; r[d-1]-=r[d]; r[d]=0
    assert r[0]==0
    return q
def T(n,k): return [2]*k+[1]*(n-2*k)
def cls(n,k): return fac(n)//(2**k*fac(k)*fac(n-2*k))
def A(n,ks):  # number of tuples in classes T_k (k in ks) with product = fixed n-cycle
    hs=[hooks(n,T(n,k)) for k in ks]
    s=F(0)
    for j in range(n):
        d=comb(n-1,j); pr=F(1)
        for h in hs: pr*=h[j]
        s+=pr*(-1)**j/F(d)**(len(ks)-1)
    tot=F(1)
    for k in ks: tot*=cls(n,k)
    return tot*s/fac(n)
for p in [5,7,11,13,17,19,23,29,31,37,41,101]:
    m=(p-1)//2; r=m-1
    a=A(p,[1,1,r,r]); bound=(m+1)*comb(p+1,3)
    print(p, a, bound, float(a/bound))
