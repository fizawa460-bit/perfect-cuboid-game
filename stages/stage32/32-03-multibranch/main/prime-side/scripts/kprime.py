import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import itertools
from fractions import Fraction
from math import factorial, comb
from collections import Counter
def _gj_rest(p, rest):
    r=0; pr=Fraction(1)
    for d in rest:
        d=tuple(sorted(d,reverse=True))
        if d==(1,)*p: continue
        aut=1
        for a,mm in Counter(d).items(): aut*=factorial(mm)
        pr*=Fraction(factorial(len(d)-1),aut); r+=1
    return p**(r-1)*pr
def kprime_npc(p,data):
    """one full point u and a pair (i,j) of (2^k,1^..) points with k_i+k_j=m: C(m,k_i)*GJ(rest)."""
    m=(p-1)//2; full=tuple([2]*m+[1])
    data=[tuple(sorted(d,reverse=True)) for d in data]
    def k_of(d):
        if set(d)<= {1,2}: return d.count(2)
        return None
    best=None
    for u in range(len(data)):
        if data[u]!=full: continue
        for i,j in itertools.combinations([x for x in range(len(data)) if x!=u],2):
            ki,kj=k_of(data[i]),k_of(data[j])
            if ki is None or kj is None or ki+kj!=m: continue
            rest=[data[x] for x in range(len(data)) if x not in (u,i,j)]
            ind=sum(sum(d)-len(d) for d in rest)
            if ind!=p-1: continue
            v=comb(m,ki)*_gj_rest(p,rest)
            assert v.denominator==1
            v=int(v)
            if best is None or v>best: best=v
    return best
