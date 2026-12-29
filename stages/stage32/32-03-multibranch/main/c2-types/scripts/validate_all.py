import sys, os, subprocess, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import needpairs as NP
from fractions import Fraction
from math import factorial
from decomp import decompositions
from blocks import blocks as _b
G=NP.G; act=NP.act
def cls(t): return min(act(g,t) for g in G)
n=int(sys.argv[1]); HUR=sys.argv[2] if len(sys.argv)>2 else os.path.join(os.path.dirname(os.path.abspath(__file__)),"hur")
mx=n//2; types=[t for t in itertools.product(range(mx+1),repeat=6) if sum(t)==2*n-2]
seen=set(); bad=0
for t in types:
    D=tuple(sorted(t))
    if D in seen: continue
    seen.add(D)
    if NP.Ncon(n,D)==0: continue
    out=subprocess.run([HUR,str(n)]+[str(x) for x in D],env=dict(os.environ,DUMP="1"),capture_output=True,text=True).stdout.split('\n')
    F=0; imp=0
    for line in out:
        if not line.startswith('T'): continue
        g=[[int(c) for c in w] for w in line.split()[1:]]
        F+=1
        if _b(g,n): imp+=1
    pred=bool(decompositions(n,D))
    flag = "" if pred==(imp>0) else "  <-- MISMATCH"
    if flag: bad+=1
    print(D,"fiber",F,"imprimitive",imp,"criterionD",pred,flag,flush=True)
print("mismatches",bad)
