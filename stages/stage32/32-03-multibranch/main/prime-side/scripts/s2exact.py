# Lemma S2: layers whose quotient and all overgroup quotients (inside A_T) are 3-point: exact bad count of Fix*(H)
# by Moebius over overgroups with the necklace formula B (all p, combinatorial).
import sys, os, collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from place import placements
from symfix import ALLSUB, preserves, ID, conj_class
from octa import group
from tgen import types
from symclass import gname
from math import factorial
from fractions import Fraction
def Bq(p,d):
    if any(p in x for x in d) or len(d)!=3: return None
    v=1
    for x in d:
        c=collections.Counter(x); a=1
        for _,mm in c.items(): a*=factorial(mm)
        v*=Fraction(factorial(len(x)-1),a)
    return v
def badfix(p,T,S):
    D=placements(p,T,S)
    if not D: return 0
    if any(len(d)!=3 for d in D): return None
    tot=0
    for d in D:
        b=Bq(p,d)
        if b is None: return None
        tot+=b
    return tot
def run(p,verbose=False):
    res=[]
    for T in types(p):
        AT=frozenset(g for g in group if preserves(g,T))
        if len(AT)==1: continue
        subs=[S for S in ALLSUB if S<=AT]
        done=set()
        for S in sorted(subs,key=len):
            if len(S)==1: continue
            cc=conj_class(S,AT)
            if cc in done: continue
            done.add(cc)
            over=[K for K in subs if K>S]
            if not placements(p,T,S): continue
            if not any(placements(p,T,K) for K in over): continue   # top layer: Lemma S1
            vals={K:badfix(p,T,K) for K in [S]+over}
            if any(v is None for v in vals.values()): continue    # not all 3-point: Lemma S3
            # Moebius: bad*(S) = sum_{K>=S} mu(S,K) bad(K); compute bad*(K) downward
            ex={}
            for K in sorted([S]+over,key=len,reverse=True):
                ex[K]=vals[K]-sum(ex[L] for L in over if L>K and L in ex)
            big=vals[S]-ex[S]
            res.append((ex[S]/big if big else float('inf'),T,gname(AT),gname(S),ex[S],big,vals[S]))
    return res
if __name__=='__main__':
    for p in [int(x) for x in sys.argv[1:]]:
        r=run(p); r.sort(key=lambda x:x[0])
        print('p',p,'S2 layers',len(r),'min ratio bad*/badbigger',[ (round(float(x[0]),3),x[1],x[2],x[3],x[4],x[5]) for x in r[:3]],flush=True)
def nfix(p,T,S):
    from hur import H
    return sum(H([list(x) for x in d]) for d in placements(p,T,S))
def detail(p):
    for x in sorted(run(p),key=lambda x:(x[1],x[3])):
        ratio,T,A,S,ex,big,tot=x
        print('  ',T,A,S,'bad*',ex,'bad-bigger',big)
