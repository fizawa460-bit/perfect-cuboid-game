# Lemma S4' check: H=1 layers where exactly one minimal subgroup sigma (an element of order 2 or 3) has Fix(sigma) nonempty.
import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from place import placements
from symfix import ALLSUB, preserves
from octa import group
from symclass import gname
from tgen import types
from lemk_ref import F
from fractions import Fraction
from h1cyc import UB, isprime, pairing_ok
import collections
for p in range(int(sys.argv[1]),int(sys.argv[2])+1):
    if not isprime(p) or p<11: continue
    stat=collections.Counter(); worst={}
    for T in types(p):
        AT=frozenset(g for g in group if preserves(g,T)); nm=gname(AT)
        if nm not in ('V4n','D4','O'): continue
        mins=[S for S in ALLSUB if S<=AT and len(S) in (2,3)]
        ne=[S for S in mins if placements(p,T,S)]
        if len(ne)==0: stat[(nm,'noBig')]+=1; continue
        if len(ne)>1: stat[(nm,'multi',len(ne))]+=1; continue
        sig=ne[0]; ks=[k for k in T if k>0]
        if not pairing_ok(p,ks): stat[(nm,'nopair')]+=1; continue
        L=Fraction(p)**(len(ks)-3)
        for k in ks: L*=F(tuple([2]*k+[1]*(p-2*k)))
        R=0
        for d in placements(p,T,sig):
            u,tag=UB(p,d)
            if u is None: R=None; break
            R+=u
        if R is None: stat[(nm,'noUB')]+=1; continue
        ok=L>R; stat[(nm,'one',gname(sig),ok)]+=1
        q=float(L/R)
        if nm not in worst or q<worst[nm][0]: worst[nm]=(q,T)
    print(p,dict(stat),{k:('%.3g'%v[0],v[1]) for k,v in worst.items()},flush=True)
