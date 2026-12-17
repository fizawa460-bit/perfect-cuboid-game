import numpy as np, itertools
from fractions import Fraction
from solve2 import data
def a5(n):
    s=0
    for x in range(-int(n**.5)-1,int(n**.5)+2):
        for y in range(-int(n**.5)-1,int(n**.5)+2):
            if x*x+y*y==n: s+=(complex(x,y)**4).real
    return round(s)/4
def chi(d): return 0 if d%2==0 else (1 if d%4==1 else -1)
def divs(n): return [d for d in range(1,n+1) if n%d==0]
R={n:48*data[n]+a5(n)/2 for n in data}
for n in sorted(R): print(n,R[n],2*n**3-9*n*n+14*n-6)
F={}
for k in range(4):
    F['s%d'%k]=lambda n,k=k: sum(d**k for d in divs(n))
    F['c%d'%k]=lambda n,k=k: sum(chi(d)*d**k for d in divs(n))
    F['cc%d'%k]=lambda n,k=k: sum(chi(n//d)*d**k for d in divs(n))
names=list(F);ns=sorted(R);y=np.array([R[n] for n in ns])
for b in range(1,7):
    hit=False
    for comb in itertools.combinations(names,b):
        A=np.array([[F[c](n) for c in comb] for n in ns],float)
        sol,_,rk,_=np.linalg.lstsq(A,y,rcond=None)
        if rk==b and np.max(np.abs(A@sol-y))<1e-6: print(comb,[str(Fraction(s).limit_denominator(1000)) for s in sol]);hit=True
    if hit: break
