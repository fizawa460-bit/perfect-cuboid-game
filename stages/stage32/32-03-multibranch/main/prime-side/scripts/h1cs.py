# Cauchy-Schwarz character bound: ntot(Q) <= p!^2/(z_i z_j sqrt(z_k z_l)) (best split); compare with L for multi-involution H=1 layers
import sys, itertools; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from place import placements
from symfix import ALLSUB, preserves
from octa import group
from symclass import gname
from tgen import types
from lemk_ref import F
from fractions import Fraction
from h1cyc import UB, isprime, pairing_ok
from math import factorial, log, sqrt
from collections import Counter
def z(l):
    c=Counter(l); r=1
    for a,m in c.items(): r*=a**m*factorial(m)
    return r
def lcs(p,d):
    # log of bound; r-point: ntot <= p!^{r-2} / (prod_{i not in S} z_i * sqrt(prod_{S} z)) with |S|=2
    zs=[log(z(x)) for x in d]; r=len(d)
    best=None
    for S in itertools.combinations(range(r),2):
        v=(r-2)*log(factorial(p)) - sum(zs[i] for i in range(r) if i not in S) - 0.5*sum(zs[i] for i in S)
        best=v if best is None else min(best,v)
    return best
for p in range(int(sys.argv[1]),int(sys.argv[2])+1,2):
    if not isprime(p): continue
    worst=None
    for T in types(p):
        AT=frozenset(g for g in group if preserves(g,T)); nm=gname(AT)
        if nm not in ('V4n','D4','O'): continue
        mins=[S for S in ALLSUB if S<=AT and len(S) in (2,3)]
        ne=[S for S in mins if placements(p,T,S)]
        if len(ne)<=1: continue
        ks=[k for k in T if k>0]
        if not pairing_ok(p,ks): continue
        lL=log(p)*(len(ks)-3)+sum(log(F(tuple([2]*k+[1]*(p-2*k)))) for k in ks)
        tot=0.0
        for S in ne:
            for d in placements(p,T,S): tot+=__import__('math').exp(lcs(p,d)-lL)
        if worst is None or tot>worst[0]: worst=(tot,T,nm)
    print(p,'max sum(CS bounds)/L = %.3g'%worst[0],worst[1:],flush=True)
