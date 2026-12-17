# Refined LP: circle catalogue with type-dependent allocations; optional assumption (S) (same-component H-cones
# at star difference 2 or 4 around a bad vertex form a seed).
import json, sys, itertools
from fractions import Fraction as Fr
from lp import linprog_free
P=['s','x','u','t','y1','y2','y3','z','zc']
h=Fr(3,2)
def lin(const,**kw): return (Fr(const),{k:Fr(v) for k,v in kw.items()})
def cands(j,pat,bsm,aB2C=Fr(9,7),aB=Fr(4,3)):
    e=pat.count('C')
    endc=((pat[0]=='C')+(pat[-1]=='C')) if j>=3 else 0
    L=[]
    if j==2: L.append(lin(Fr(1,4)))                                          # singleton / H-pair
    if j==4 and bsm: L.append(lin(3+e))                                      # bigon (alpha 2)
    if j==3: L.append(lin(3+e,u=-h) if e>0 else lin(3,u=3))                  # (3,3,3), <=1 inner cone
    if j==2 and pat=='S': L+=[lin(3,s=-h), lin(0,x=h)]                       # (2,3,2,3),(2,2,2,6)
    if j==3 and pat=='SS': L.append(lin(3,s=h))
    if j==6 and bsm and pat[0]=='S' and pat[-1]=='S': L.append(lin(9+e,x=-Fr(9,2)))   # ends = shared smooth w
    # (2,4,2,4): no 2C: 2S->y3, 4->3-y3 ; one 2C: 2C->y1, 2S->y2, 4->(6-y1-y2)/2
    if j==2 and pat=='S': L+=[lin(0,y3=h), lin(0,y2=h)]
    if j==2 and pat=='C': L.append(lin(1,y1=h))
    if j==4 and bsm and pat[0]=='S' and pat[2]=='S': L.append(lin(Fr(9,2)+e,y3=-h))          # (2,4,2,4) no 2C
    if j==4 and bsm and sorted(pat[0]+pat[2])==['C','S'] and pat[1]=='S': L.append(lin(Fr(9,2)+e,y1=-Fr(3,4),y2=-Fr(3,4)))  # one 2C
    # L=7 special (2,2,2,2,3,3,3): 2S->z ; no cone: 3->(10-4z)/3 ; one cone: 3 with cone->zc, 3SS->10-4z-2zc
    if j==2 and pat=='S': L.append(lin(0,z=h))
    if j==3:
        if e==0: L.append(lin(5,z=-2))
        if e>0: L.append(lin(e,zc=h))
        else: L.append(lin(15,z=-6,zc=-3))
    # class B
    if j==2 and pat=='C': L.append(lin(h*aB2C+1,t=-2))
    else: L.append(lin(h*aB+e,t=endc))
    return L
def solve(confs_file,S=False,verbose=True):
    C=json.load(open(confs_file))
    types={}; confs=[]
    for deg in ('8','4'):
        for conf in C[deg]:
            const=Fr(0); ts=[]
            for f in conf:
                if f[0]=='int': const+=h*(6-int(deg))+f[1]
                else:
                    key=(f[0],f[1],deg=='8'); types.setdefault(key,len(types)); ts.append(types[key])
            confs.append((deg,conf,const,ts))
    nv=len(P)+len(types)+1; iK=nv-1; A=[];b=[]
    for key,i in types.items():
        for const,co in cands(*key):
            row=[0.0]*nv; row[len(P)+i]=-1
            for k,v in co.items(): row[P.index(k)]+=float(v)
            A.append(row); b.append(-float(const))
    for deg,conf,const,ts in confs:
        row=[0.0]*nv; row[iK]=-1
        for i in ts: row[len(P)+i]+=1
        A.append(row); b.append(-float(const))
    c=[0.0]*nv; c[iK]=1
    x=linprog_free(c,A,b)
    return x[iK],{p:x[i] for i,p in enumerate(P)}
if __name__=="__main__":
    K,p=solve(sys.argv[1]); print("K=",K); print({k:round(v,5) for k,v in p.items()})
