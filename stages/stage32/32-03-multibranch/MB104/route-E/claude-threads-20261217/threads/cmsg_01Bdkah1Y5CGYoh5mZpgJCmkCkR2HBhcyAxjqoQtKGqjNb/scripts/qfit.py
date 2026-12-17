import numpy as np, itertools
from fractions import Fraction
N=70
def ser(f): return [f(n) for n in range(N)]
def mul(a,b):
    c=[0]*N
    for i,x in enumerate(a):
        if x:
            for j in range(N-i): c[i+j]+=x*b[j]
    return c
T0=[0]*N;T1=[0]*N
for k in range(-10,11):
    if 4*k*k<N: T0[4*k*k]+=1
    if (2*k+1)**2<N: T1[(2*k+1)**2]+=1
def sig(n): return sum(d for d in range(1,n+1) if n%d==0)
def E2(s): return [1 if n==0 else (-24*sig(n//s) if n%s==0 else 0) for n in range(N)]
def pw(a,k):
    r=[1]+[0]*(N-1)
    for _ in range(k): r=mul(r,a)
    return r
def M(i,j): return mul(pw(T0,i),pw(T1,j))
def D(a): return [n*x for n,x in enumerate(a)]
B={}
B['M11']=M(1,1);B['M31']=M(3,1);B['M51']=M(5,1);B['M15']=M(1,5);B['M71']=M(7,1);B['M35']=M(3,5)
B['DM11']=D(B['M11']);B['DM31']=D(B['M31']);B['D2M11']=D(D(B['M11']))
for s in (4,8,16):
    B['E%dM11'%s]=mul(E2(s),B['M11']);B['E%dM31'%s]=mul(E2(s),B['M31'])
for k,v in B.items(): assert all(v[n]==0 for n in range(N) if n%4!=1),k
a0={5:2,9:1,13:2,17:2,21:0,25:3}
for n,v in a0.items(): assert B['M11'][n]==2*v
a2={5:2,9:16,13:66,17:152,21:288,25:552,29:866,33:1200,37:1842,41:2600,45:3218,49:4416,53:5666}
import sys
extra=eval(sys.argv[1]) if len(sys.argv)>1 else {}
names=list(B);ns=sorted(a2);y=np.array([a2[n] for n in ns],float)
found=[]
for b in range(1,9):
    for comb in itertools.combinations(names,b):
        A=np.array([[B[c][n] for c in comb] for n in ns],float)
        sol,_,rk,_=np.linalg.lstsq(A,y,rcond=None)
        if rk<b: continue
        if np.max(np.abs(A@sol-y))<1e-6:
            found.append((b,comb,sol))
    if found: break
for b,c,s in found[:20]:
    pred={n:sum(si*B[ci][n] for si,ci in zip(s,c)) for n in (57,61,65,69)}
    print(b,c,[str(Fraction(x).limit_denominator(5000)) for x in s],{k:round(v,3) for k,v in pred.items()})
print(len(found))
