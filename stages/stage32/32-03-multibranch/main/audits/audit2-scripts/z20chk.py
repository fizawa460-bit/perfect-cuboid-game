import itertools
from fractions import Fraction as F
from collections import Counter
n=5
P=list(itertools.permutations(range(n)))
def mul(a,b): return tuple(a[b[i]] for i in range(n))  # a after b
def inv(a):
    r=[0]*n
    for i,x in enumerate(a): r[x]=i
    return tuple(r)
def ctype(a):
    seen=set();t=[]
    for i in range(n):
        if i in seen: continue
        j=i;c=0
        while j not in seen: seen.add(j); j=a[j]; c+=1
        t.append(c)
    return tuple(sorted(t,reverse=True))
cls=lambda k: [g for g in P if ctype(g)==tuple([2]*k+[1]*(n-2*k))]
def trans(gs):
    S={0};fr=[0]
    while fr:
        x=fr.pop()
        for g in gs:
            for y in (g[x],inv(g)[x]):
                if y not in S: S.add(y); fr.append(y)
    return len(S)==n
def count(ks):
    C=[cls(k) for k in ks]; tot=Counter()
    for tup in itertools.product(*C[:-1]):
        pr=tuple(range(n))
        for g in tup: pr=mul(pr,g)
        last=inv(pr)
        if ctype(last)!=tuple([2]*ks[-1]+[1]*(n-2*ks[-1])): continue
        gs=tup+(last,)
        if not trans(gs): continue
        tot[ctype(mul(gs[0],gs[1]))]+=1
    return {k:v//120 for k,v in tot.items()},sum(tot.values())//120
print('0211 (0,inf,-1,b,1/b):',count((2,2,2,1,1)))
