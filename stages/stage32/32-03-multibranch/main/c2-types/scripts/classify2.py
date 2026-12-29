# Split the needed (C2) pairs of PR #1976 (needpairs.py: Lemma F + equal Hurwitz number) into types:
#  M  : mirror pair, B = class of c(A)  (c = complex conjugation on labels: swap i <-> -i)
#  R0 : same digit multiset, not mirror, admissible with equal s-vectors (re-pairing keeping the axis sums)
#  R1 : same digit multiset, s-vectors differ by +-(e_chi - e_psi)  (re-pairing shifting two axis sums by 1)
#  X  : different digit multisets with equal Hurwitz number
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import needpairs as NP
from fractions import Fraction
from math import factorial
G=NP.G; act=NP.act
def cconj(t): return (t[0],t[1],t[2],t[3],t[5],t[4])
def cls(t): return min(act(g,t) for g in G)
def svec(n,t): return tuple(t[x]+t[y] for x,y in NP.PAIRS)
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
    print(f"n={n} classes={len(reps)} chiral={sum(1 for A in reps if cls(cconj(A))!=A)}",flush=True)
    for r in NP.ROWS:
        cnt={'M':0,'R0':0,'R1':0,'X':0}
        for i,A in enumerate(reps):
            for B in reps[i+1:]:
                if H[tuple(sorted(A))]!=H[tuple(sorted(B))]: continue
                if not any(NP.admissible(n,A,t2,NP.CONF[r]) for t2 in C[B]): continue
                if sorted(A)!=sorted(B): cnt['X']+=1; continue
                if cls(cconj(A))==B: cnt['M']+=1; continue
                sA=svec(n,A)
                if any(svec(n,t2)==sA for t2 in C[B]): cnt['R0']+=1
                else: cnt['R1']+=1
        tot=sum(cnt.values())
        print(f"   {r}: total={tot} {cnt}",flush=True)
for n in map(int,sys.argv[1:]): run(n)
