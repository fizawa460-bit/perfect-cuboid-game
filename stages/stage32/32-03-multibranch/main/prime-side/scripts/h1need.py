# For multi-involution H=1 layers: K_max = max_i (bad_gen(T)-UB(Q^sigma_i)) / sum_{j != i} UB(Q^sigma_j)  ; a bound n(Q)<=K*UB(Q) closes if K<K_max
import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from place import placements
from symfix import ALLSUB, preserves
from octa import group
from symclass import gname
from tgen import types
from lemk_ref import F
from fractions import Fraction
from h1cyc import UB, isprime, pairing_ok
for p in range(int(sys.argv[1]),int(sys.argv[2])+1):
    if not isprime(p) or p<11: continue
    worst=None
    for T in types(p):
        AT=frozenset(g for g in group if preserves(g,T)); nm=gname(AT)
        if nm not in ('V4n','D4','O'): continue
        mins=[S for S in ALLSUB if S<=AT and len(S) in (2,3)]
        ne=[S for S in mins if placements(p,T,S)]
        if len(ne)<=1: continue
        ks=[k for k in T if k>0]
        if not pairing_ok(p,ks): print('nopair',T); continue
        L=Fraction(p)**(len(ks)-3)
        for k in ks: L*=F(tuple([2]*k+[1]*(p-2*k)))
        U=[]
        for S in ne:
            s=0
            for d in placements(p,T,S):
                u,tag=UB(p,d)
                if u is None: s=None; break
                s+=u
            U.append((gname(S),s))
        if any(u is None for _,u in U): print('noUB',T,U); continue
        tot=sum(u for _,u in U)
        K=max((L-u)/(tot-u) for _,u in U)
        if worst is None or K<worst[0]: worst=(K,T,nm,[(g,int(u)) for g,u in U])
        print(p,T,nm,'Kmax %.4g'%float(K),'  Kmax/p^2 %.3g'%(float(K)/p/p))
    print(p,'WORST',float(worst[0]),worst[1:],flush=True)
