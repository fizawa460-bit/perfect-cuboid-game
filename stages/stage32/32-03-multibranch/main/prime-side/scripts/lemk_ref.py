# Refined Lemma K: bad*(H) >= sum_pi N_pc(Q^H_pi) - bad(Big), Big over 3-point overgroups computed exactly (Moebius not needed: bad(Big) <= sum over minimal... use exact union via Moebius on overgroups).
import sys, os; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from place import placements
from symfix import ALLSUB, preserves, conj_class
from octa import group
from symclass import gname
from s2exact import Bq
from math import factorial
from fractions import Fraction
import collections
def F(x):
    c=collections.Counter(x); a=1
    for _,k in c.items(): a*=factorial(k)
    return Fraction(factorial(len(x)-1),a)
def npc(p,d):
    m=(p-1)//2; full=tuple([2]*m+[1])
    d=[tuple(sorted(x,reverse=True)) for x in d]
    if sum(1 for x in d if x==full)<2: return 0
    rest=list(d); rest.remove(full); rest.remove(full)
    v=Fraction(p)**(len(rest)-1)
    for x in rest: v*=F(x)
    return v
def badfix3(p,T,K):
    D=placements(p,T,K)
    if any(len(d)!=3 for d in D): return None
    return sum(Bq(p,d) for d in D)
def check(p,T,S,AT):
    subs=[K for K in ALLSUB if K<=AT]
    over=[K for K in subs if K>S]
    vals={K:badfix3(p,T,K) for K in over}
    if any(v is None for v in vals.values()): return None
    ex={}
    for K in sorted(over,key=len,reverse=True):
        ex[K]=vals[K]-sum(ex[L] for L in over if L>K)
    bigbad=sum(ex.values())
    N=sum(npc(p,d) for d in placements(p,T,S))
    return N,bigbad
if __name__=='__main__':
    def isprime(n): return n>1 and all(n%q for q in range(2,int(n**.5)+1))
    for p in range(11,int(sys.argv[1])+1):
        if not isprime(p): continue
        m=(p-1)//2; Ts=[]
        if p%3==1: Ts.append(((p-1)//3,)*6)
        for c in range(1,m):
            a=p-1-2*c
            if 0<a<=m and a!=c: Ts.append((a,a,c,c,c,c))
        worst=None; cnt=0
        for T in Ts:
            AT=frozenset(g for g in group if preserves(g,T)); done=set()
            for S in ALLSUB:
                if S<=AT and gname(S) in ('V4nn','D3','C2e'):
                    cc=conj_class(S,AT)
                    if cc in done: continue
                    done.add(cc)
                    if not placements(p,T,S): continue
                    r=check(p,T,S,AT)
                    if r is None: print(p,T,gname(S),'overgroup not 3-point'); continue
                    N,bb=r; cnt+=1
                    if bb==0: continue
                    q=N/bb
                    if worst is None or q<worst[0]: worst=(q,T,gname(S),N,bb)
        print(p,'layers',cnt,'min N_pc/badBig',(float(worst[0]),worst[1:]) if worst else None,flush=True)
