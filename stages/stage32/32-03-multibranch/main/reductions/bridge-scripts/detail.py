import sys
sys.argv=[sys.argv[0]]+sys.argv[1:]
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import needpairs as N
from fractions import Fraction
from math import factorial
import itertools
def detail(n, rowname, show=20):
    mx=n//2; types=[t for t in itertools.product(range(mx+1),repeat=6) if sum(t)==2*n-2]
    H={}
    for t in types:
        k=tuple(sorted(t))
        if k not in H: H[k]=Fraction(N.Ncon(n,k),factorial(n))
    cls={}
    for t in types:
        if H[tuple(sorted(t))]==0: continue
        cls.setdefault(min(N.act(g,t) for g in N.G),[]).append(t)
    reps=sorted(cls); m=(n-1)//2
    led=[(A,B) for i,A in enumerate(reps) for B in reps[i+1:] if sorted(A)==sorted(B) and n%2 and all(any(X[x]==m and X[y]==m for x,y in N.PAIRS) for X in (A,B))]
    conf=N.CONF[rowname]
    adm=lambda A,B: any(N.admissible(n,A,t2,conf) for t2 in cls[B])
    print(n,rowname,'ledger pairs',len(led),'of which admissible',sum(adm(A,B) for A,B in led))
    for A,B in led: print('   ledger',A,B,'needed' if adm(A,B) else 'never a solution pair')
for n in map(int,sys.argv[1:]):
    for r in N.ROWS: detail(n,r)
