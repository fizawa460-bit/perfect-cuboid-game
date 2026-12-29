import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from symfix import layers, full_pair_npc, ID
from hur import H
import itertools
from tgen import types
bad=0; n=0
for p in (7,11,13):
    m=(p-1)//2; full=tuple([2]*m+[1])
    for T in types(p)[:60]:
        AT,subs,fix,exact=layers(p,T)
        for S in subs:
            for data,h in fix[S][1]:
                idx=[i for i,d in enumerate(data) if tuple(sorted(d,reverse=True))==full]
                for u,v in itertools.combinations(idx,2):
                    cl=[d for i,d in enumerate(data) if i not in (u,v)]
                    direct=p*H(cl+[(p,)])
                    # formula for this pair
                    from fractions import Fraction
                    from math import factorial
                    from collections import Counter
                    r=0; pr=Fraction(1)
                    for d in cl:
                        if len(d)==p: continue
                        aut=1
                        for a,mm in Counter(d).items(): aut*=factorial(mm)
                        pr*=Fraction(factorial(len(d)-1),aut); r+=1
                    f=p**(r-1)*pr
                    n+=1
                    if f!=direct: bad+=1; print('MISMATCH',p,T,data,f,direct)
print('GJ checks',n,'mismatch',bad)
