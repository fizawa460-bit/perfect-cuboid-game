from itertools import combinations, permutations
from collections import Counter
n=8
trans=list(combinations(range(n),2))
def perm_of(ts):
    p=list(range(n))
    for (a,b) in ts:  # compose left-to-right as functions applied right-first; product type is what matters
        p=[ (b if x==a else a if x==b else x) for x in p]
    return tuple(p)
def mul(p,q): return tuple(p[q[i]] for i in range(n))
def ctype(p):
    seen=set();t=[]
    for i in range(n):
        if i in seen: continue
        j=i;l=0
        while j not in seen: seen.add(j);j=p[j];l+=1
        t.append(l)
    return tuple(sorted([x for x in t if x>1],reverse=True))
dbl=[]
for t1,t2 in combinations(trans,2):
    if not set(t1)&set(t2): dbl.append(perm_of([t1,t2]))
cnt=Counter(); cls=Counter()
for P in dbl:
    for Q in dbl:
        cnt[ctype(mul(P,Q))]+=1
# class sizes in S_8 for each type to get per-element counts
from math import factorial
def csize(t):
    c=Counter(t);fixed=n-sum(t);d=factorial(fixed)
    for k,v in c.items(): d*=k**v*factorial(v)
    return factorial(n)//d
for t,v in sorted(cnt.items()): print(t, v/csize(t) if t else v)
