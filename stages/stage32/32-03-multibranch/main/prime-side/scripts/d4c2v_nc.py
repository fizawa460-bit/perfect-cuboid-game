import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from place import placements
from symfix import ALLSUB, preserves, conj_class
from octa import group
from symclass import gname
from lemk_ref import badfix3, F
from fractions import Fraction
import collections
def isprime(n): return n>1 and all(n%q for q in range(2,int(n**.5)+1))
for p in range(11,int(sys.argv[1])+1):
    if not isprime(p): continue
    m=(p-1)//2; worst=None
    for c in range(1,m):
        a=p-1-2*c
        if not (0<a<=m and a!=c): continue
        T=(a,a,c,c,c,c); AT=frozenset(g for g in group if preserves(g,T))
        for S in ALLSUB:
            if not (S<=AT and gname(S)=='C2v'): continue
            g=[x for x in S if x!=tuple(range(6))][0]
            if g[0]==0: continue   # center (fixes 0,inf): skip
            D=placements(p,T,S)
            if not D: continue
            over=[K for K in ALLSUB if K<=AT and K>S]
            vals={K:badfix3(p,T,K) for K in over}
            assert all(v is not None for v in vals.values()), (T,[gname(K) for K in over])
            ex={}
            for K in sorted(over,key=len,reverse=True): ex[K]=vals[K]-sum(ex[L] for L in over if L>K)
            big=sum(ex.values())
            # lower bound: S(p;a,c)*F(A)^2 per placement with shape (A,A,C_a,C_c)
            lb=0
            for d in D:
                cnt=collections.Counter(d)
                Ca=tuple([2]*a+[1]*(p-2*a)); Cc=tuple([2]*c+[1]*(p-2*c))
                Cs=sorted([tuple(sorted(x,reverse=True)) for x in d])
                A=[x for x in Cs if Cs.count(x)==2 and x not in (Ca,Cc)]
                if A and Ca in Cs and Cc in Cs:
                    lb+=p*F(Ca)*F(Cc)*F(A[0])**2
            if big==0: continue
            r=lb/big
            if worst is None or r<worst[0]: worst=(r,T,lb,big)
            break
    print(p,'min lb/badBig',(float(worst[0]),worst[1:]) if worst else None,flush=True)
