# For H=1 layers of V4n/D4/O types: compare R = bad_gen(T) - bad_gen(Q^sigma1) with sum over other minimal K of n(Q^K) (all legs)
import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from place import placements
from symfix import ALLSUB, preserves
from octa import group
from symclass import gname
from tgen import types
from hur import H
from lemk_ref import F
from fractions import Fraction
from h1cyc import UB, isprime
p=int(sys.argv[1])
for T in types(p):
    AT=frozenset(g for g in group if preserves(g,T)); nm=gname(AT)
    if nm not in ('V4n','D4','O'): continue
    ks=[k for k in T if k>0]
    L=Fraction(p)**(len(ks)-3)
    for k in ks: L*=F(tuple([2]*k+[1]*(p-2*k)))
    mins=[S for S in ALLSUB if S<=AT and len(S) in (2,3) and S!=AT]
    rows=[]
    for S in mins:
        D=placements(p,T,S)
        if not D: continue
        nn=sum(H([tuple(x) for x in d]) for d in D)
        ub=0
        for d in D:
            u,_=UB(p,d); ub=ub+u if u is not None else None
        rows.append((gname(S),int(nn),ub and int(ub)))
    if not rows: continue
    best=max(r[2] or 0 for r in rows)
    tot=sum(r[1] for r in rows)
    print(T,nm,'L',int(L),'sumN',tot,'L/sumN %.3g'%(float(L)/tot if tot else 0),rows,flush=True)
