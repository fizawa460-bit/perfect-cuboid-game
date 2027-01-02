import itertools
from collections import Counter
n=5
P=list(itertools.permutations(range(n)))
def mul(a,b): return tuple(a[b[i]] for i in range(n))
def inv(a):
    r=[0]*n
    for i in range(n): r[a[i]]=i
    return tuple(r)
def ctype(p):
    seen=set();t=[]
    for i in range(n):
        if i in seen: continue
        j=i;l=0
        while j not in seen: seen.add(j);j=p[j];l+=1
        t.append(l)
    return tuple(sorted(t,reverse=True))
ID=tuple(range(n))
cls={}
for p in P:
    c=ctype(p)
    if all(x<=2 for x in c): cls.setdefault(c,[]).append(p)
ind={c:sum(x-1 for x in c) for c in cls}
def transitive(gs):
    reach={0};ch=True
    while ch:
        ch=False
        for g in gs:
            for x in list(reach):
                if g[x] not in reach: reach.add(g[x]);ch=True
    return len(reach)==n
# count via character-free brute force with meet-in-middle on products: tuples of 6 with total index 8
types=list(cls)
tot=Counter()
import sys
# products of first 3 and last 3
def prods(tts):
    d=Counter()
    for gs in itertools.product(*[cls[t] for t in tts]):
        pr=ID
        for g in gs: pr=mul(pr,g)
        d[pr]+=1
    return d
total=0
res={}
for tt in itertools.product(types,repeat=6):
    if sum(ind[t] for t in tt)!=8: continue
    # count tuples with product 1 (not yet transitivity) via meet in middle
    L=prods(tt[:3]); R=prods(tt[3:])
    c=sum(L[p]*R[inv(p)] for p in L)
    res[tt]=c
print(len(res), 'type tuples; total (incl intransitive, not /conj):', sum(res.values()))
print('rough orbit count', sum(res.values())/120)

# exact transitive count (brute force over tuples with total index 8); conjugation acts freely on transitive tuples here
import time
t0=time.time()
def count_trans(tt):
    c=0
    for gs5 in itertools.product(*[cls[t] for t in tt[:5]]):
        pr=ID
        for g in gs5: pr=mul(pr,g)
        last=inv(pr)
        if ctype(last)!=tt[5]: continue
        gs=gs5+(last,)
        if transitive(gs): c+=1
    return c
T={}
for tt in res:
    if res[tt]==0: continue
    T[tt]=count_trans(tt)
tot=sum(T.values())
print('transitive tuples',tot,'orbits',tot/120, 'time',time.time()-t0)
import collections
byk=collections.Counter()
for tt,c in T.items(): byk[tuple(sorted(tt))]+=c//120
print(sorted(byk.items()))
