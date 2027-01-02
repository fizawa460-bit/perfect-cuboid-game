# geometric-progression configuration, exact fibre structure for m=1,2,3 (mod p computations)
import numpy as np, itertools, sys
from polymod import *
def points(F,m):
    P={}
    P['inf']=(F.const(1),F.const(0))
    P['2']=(F.const(2),F.const(1)); P['-2']=(F.const(-2),F.const(1))
    for k in range(1,4*m+2,2):
        P['c%d'%k]=(F.add(F.mono(2*k),F.const(1)),F.mono(k))
    return P
def Lval(F,s,x):  # linear form of root s evaluated at x (homogeneous)
    return F.sub(F.mul(s[1],x[0]),F.mul(s[0],x[1]))
def formval(F,roots,x):
    r=F.const(1)
    for s in roots: r=F.mul(r,Lval(F,s,x))
    return r
def formcoef(F,roots):
    # binary form prod (den_s W - num_s Z): list coeffs of W^j Z^(d-j), index j
    co=[F.const(1)]
    for s in roots:
        new=[np.zeros(0,dtype=np.int64)]*(len(co)+1)
        for j,c in enumerate(co):
            new[j+1]=F.add(new[j+1],F.mul(c,s[1]))
            new[j]=F.sub(new[j],F.mul(c,s[0]))
        co=new
    return co
def harmonic(F,p,q,r,s):
    pn,pd=p;qn,qd=q;rn,rd=r;sn,sd=s
    t1=F.mul(F.mul(pn,qn),F.mul(rd,sd)); t2=F.mul(F.mul(rn,sn),F.mul(pd,qd))
    u=F.add(F.mul(pn,qd),F.mul(qn,pd)); v=F.add(F.mul(rn,sd),F.mul(sn,rd))
    return F.sub(F.smul(2,F.add(t1,t2)),F.mul(u,v))
def pairings(lst):
    if not lst: yield []; return
    a=lst[0]
    for i in range(1,len(lst)):
        rest=lst[1:i]+lst[i+1:]
        for pr in pairings(rest): yield [(a,lst[i])]+pr
def gcdall(F,conds):
    g=conds[0]
    for c in conds[1:]:
        g=F.gcd(g,c)
        if len(g)<=1: return g
    if len(g): g=F.smul(F.inv(g[-1]),g)
    return g
