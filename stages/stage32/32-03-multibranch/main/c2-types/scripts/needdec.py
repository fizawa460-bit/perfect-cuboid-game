# Needed (C2) pairs split by type (M/R0/R1/X) and by whether the digit multiset admits decomposable legs (criterion D).
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import needpairs as NP
from fractions import Fraction
from math import factorial
from decomp import decompositions
G=NP.G; act=NP.act
def cconj(t): return (t[0],t[1],t[2],t[3],t[5],t[4])
def cls(t): return min(act(g,t) for g in G)
def svec(t): return tuple(t[x]+t[y] for x,y in NP.PAIRS)
def run(n):
    mx=n//2; types=[t for t in itertools.product(range(mx+1),repeat=6) if sum(t)==2*n-2]
    H={}
    for t in types:
        k=tuple(sorted(t))
        if k not in H: H[k]=Fraction(NP.Ncon(n,k),factorial(n))
    C={}
    for t in types:
        if H[tuple(sorted(t))]==0: continue
        C.setdefault(cls(t),[]).append(t)
    reps=sorted(C)
    dec={D:bool(decompositions(n,D)) for D in H if H[D]>0}
    ndec=sum(dec.values())
    print(f"n={n} multisets={len(dec)} decomposable multisets={ndec} : {sorted(D for D in dec if dec[D])}",flush=True)
    for r in NP.ROWS:
        cnt={}
        for i,A in enumerate(reps):
            for B in reps[i+1:]:
                if H[tuple(sorted(A))]!=H[tuple(sorted(B))]: continue
                if not any(NP.admissible(n,A,t2,NP.CONF[r]) for t2 in C[B]): continue
                DA,DB=tuple(sorted(A)),tuple(sorted(B))
                if DA!=DB: ty='X'
                elif cls(cconj(A))==B: ty='M'
                elif any(svec(t2)==svec(A) for t2 in C[B]): ty='R0'
                else: ty='R1'
                m=n//2
                if n%2==0 and DA.count(m)>=2: d='full'
                elif dec[DA] or dec[DB]: d='part'
                else: d='prim'
                cnt[(ty,d)]=cnt.get((ty,d),0)+1
        tot=sum(cnt.values())
        print(f"   {r}: total={tot} "+" ".join(f"{a}/{b}={v}" for (a,b),v in sorted(cnt.items())),flush=True)
for n in map(int,sys.argv[1:]): run(n)
