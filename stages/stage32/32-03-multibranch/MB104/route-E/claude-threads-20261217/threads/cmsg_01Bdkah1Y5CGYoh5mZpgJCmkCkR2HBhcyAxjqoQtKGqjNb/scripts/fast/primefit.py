import numpy as np, itertools
from solve2 import data
def isprime(n): return n>1 and all(n%q for q in range(2,int(n**.5)+1))
def primary(p):
    for u in range(1,int(p**.5)+1):
        v2=p-u*u;v=int(round(v2**.5))
        if v*v==v2:
            for a in [complex(u,v),complex(-u,v),complex(u,-v),complex(-u,-v),complex(v,u),complex(-v,u),complex(v,-u),complex(-v,-u)]:
                x,y=int(a.real),int(a.imag)
                # primary: x odd, y even, x+y = 1 mod 4
                if x%2==1 and y%2==0 and (x+y)%4==1: return complex(x,y)
ps=[n for n in sorted(data) if isprime(n)]
feats={}
for p in ps:
    pi=primary(p)
    f={'p3':p**3,'p2':p**2,'p1':p,'1':1}
    for k in (1,2,3,4,6,8):
        z=pi**k; f['Re%d'%k]=round(z.real); f['Im%d'%k]=round(z.imag)
    feats[p]=f
names=list(feats[ps[0]])
y=np.array([data[p] for p in ps],float)
for b in range(1,7):
    for comb in itertools.combinations(names,b):
        A=np.array([[feats[p][c] for c in comb] for p in ps],float)
        sol,res,rk,_=np.linalg.lstsq(A,y,rcond=None)
        if rk<b: continue
        if np.max(np.abs(A@sol-y))<1e-6: print(comb,sol)
print(ps,[ (p,primary(p)) for p in ps])
