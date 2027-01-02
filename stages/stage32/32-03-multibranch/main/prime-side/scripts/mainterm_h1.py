# For multi-involution H=1 layers: log10( L / sum_j M0(Q^{sigma_j}) ), M0 = main (trivial+sign) term of ntot
import sys, math; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from place import placements
from symfix import ALLSUB, preserves
from octa import group
from symclass import gname
from tgen import types
from lemk_ref import F
from h1cyc import isprime, pairing_ok
from collections import Counter
def lz(l):
    c=Counter(l); return sum(m*math.log(a)+math.lgamma(m+1) for a,m in c.items())
def sgn(l): return (-1)**(sum(l)-len(l))
def lM0(p,d):
    r=len(d); v=(r-2)*math.lgamma(p+1)-sum(lz(x) for x in d)
    s=1+math.prod(sgn(x) for x in d)
    return v+math.log(s) if s>0 else -1e9
for p in range(int(sys.argv[1]),int(sys.argv[2])+1,2):
    if not isprime(p): continue
    worst=None
    for T in types(p):
        AT=frozenset(g for g in group if preserves(g,T)); nm=gname(AT)
        if nm not in ('V4n','D4','O'): continue
        ne=[S for S in ALLSUB if S<=AT and len(S) in (2,3) and placements(p,T,S)]
        if len(ne)<=1: continue
        ks=[k for k in T if k>0]
        if not pairing_ok(p,ks): continue
        lL=math.log(p)*(len(ks)-3)+sum(math.log(F(tuple([2]*k+[1]*(p-2*k)))) for k in ks)
        tot=sum(math.exp(lM0(p,d)-lL) for S in ne for d in placements(p,T,S))
        if worst is None or tot>worst[0]: worst=(tot,T,nm)
    print(p,'max sum M0/L = %.3e'%worst[0],worst[1:],flush=True)
