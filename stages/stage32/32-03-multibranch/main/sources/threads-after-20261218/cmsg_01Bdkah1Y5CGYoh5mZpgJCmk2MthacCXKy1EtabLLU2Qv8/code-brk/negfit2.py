from fractions import Fraction as Fr
import sys
from negfit import solve, load, sig
NX=260
def ser(f): return [f(k) for k in range(NX)]
A=[0]*NX; Bt=[0]*NX
n=0
while 4*n*n<NX:
    A[4*n*n]+= (1 if n==0 else 2); n+=1
n=0
while (2*n+1)**2<NX:
    Bt[(2*n+1)**2]+=2; n+=1
E2=[0]*NX; E2[0]=1
for k in range(1,NX//4+1):
    if 4*k<NX: E2[4*k]=-24*sig(k,1)
def mul(a,b):
    c=[0]*NX
    for i,x in enumerate(a):
        if x:
            for j in range(NX-i):
                if b[j]: c[i+j]+=x*b[j]
    return c
from functools import lru_cache
@lru_cache(None)
def pw(name,e):
    base={'A':A,'B':Bt,'E':E2}[name]
    if e==0:
        t=[0]*NX;t[0]=1;return tuple(t)
    return tuple(mul(list(pw(name,e-1)),base))
def basis(k2):  # k2 = 2*weight
    out=[]
    for l in range(k2//4+1):
        rest=k2-4*l
        for j in range(rest+1):
            i=rest-j
            if j%4!=1: continue
            t=mul(mul(list(pw('A',i)),list(pw('B',j))),list(pw('E',l)))
            out.append(((i,j,l),t))
    return out
f=sys.argv[1]; D=load(f); ws=[int(x) for x in sys.argv[2:]]
ds=sorted(D)
B=[]
for w in ws: B+=basis(2*w)
# include d with zero value below first data point (d≡1 mod4 from 1)
pts=[d for d in range(1,max(ds)+1,4)]
vals=[D.get(d,0) for d in pts]
Am=[[b[1][d] for b in B] for d in pts]
sol,bad,R=solve(Am,vals)
print(ws,"dim",len(B),"rank",R,"pts",len(pts),"inconsistent",bad)
if bad==0:
    for (lab,_),s in zip(B,sol):
        if s: print(lab,s)
