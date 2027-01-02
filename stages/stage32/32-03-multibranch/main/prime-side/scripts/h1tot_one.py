# Rigorous per-p check for H=1 layers with several minimal subgroups having Fix:
# bad*(1) >= L - UB(Q^sigma) - sum_{K' minimal, K' != sigma} ntot(Q^{K'})   (best sigma)
import sys, time; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from place import placements
from symfix import ALLSUB, preserves
from octa import group
from symclass import gname
from tgen import types
from lemk_ref import F
from fractions import Fraction
from h1cyc import UB, isprime, pairing_ok
from hur import Tup, chi
from math import factorial
p=int(sys.argv[1]); ONLY=eval(sys.argv[2])
res=[]
for T in [ONLY]:
    AT=frozenset(g for g in group if preserves(g,T)); nm=gname(AT)
    if nm not in ('V4n','D4','O'): continue
    mins=[S for S in ALLSUB if S<=AT and len(S) in (2,3)]
    ne=[S for S in mins if placements(p,T,S)]
    if len(ne)<=1: continue
    ks=[k for k in T if k>0]
    if not pairing_ok(p,ks): print('skip(S0)',T); continue
    L=Fraction(p)**(len(ks)-3)
    for k in ks: L*=F(tuple([2]*k+[1]*(p-2*k)))
    U={}; N={}
    for S in ne:
        u=0; n=0
        for d in placements(p,T,S):
            uu,_=UB(p,d); u+=uu
            t0=time.time(); n+=Fraction(Tup(tuple(tuple(sorted(x,reverse=True)) for x in d)),factorial(p)); chi.cache_clear()
        U[S]=u; N[S]=n
    best=max(L-U[S]-sum(N[K] for K in ne if K!=S) for S in ne)
    print(p,T,nm,'sub/L %.3e'%float(1-best/L),'OK' if best>0 else 'FAIL',flush=True)
