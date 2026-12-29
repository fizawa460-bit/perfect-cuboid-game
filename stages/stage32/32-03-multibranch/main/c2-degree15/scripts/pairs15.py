import sys, os, json, itertools
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import needpairs as N
from fractions import Fraction
from math import factorial
n=int(sys.argv[1])
types=[t for t in itertools.product(range(n//2+1),repeat=6) if sum(t)==2*n-2]
Hs={}
for t in types:
    k=tuple(sorted(t))
    if k not in Hs: Hs[k]=Fraction(N.Ncon(n,k),factorial(n))
cls={}
for t in types:
    if Hs[tuple(sorted(t))]: cls.setdefault(min(N.act(g,t) for g in N.G),[]).append(t)
reps=sorted(cls)
out={}
for r in N.ROWS:
    L=[]
    for i,A in enumerate(reps):
        for B in reps[i+1:]:
            if Hs[tuple(sorted(A))]!=Hs[tuple(sorted(B))]: continue
            if any(N.admissible(n,A,t2,N.CONF[r]) for t2 in cls[B]): L.append([A,B])
    out[r]=L
json.dump({'n':n,'pairs':out,'size':{str(k):str(v) for k,v in Hs.items()}},open(f'pairs{n}.json','w'))
print({r:len(v) for r,v in out.items()})
