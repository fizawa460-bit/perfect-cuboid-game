import itertools
from collections import Counter
# S4 permutations as tuples
P=list(itertools.permutations(range(4)))
def mul(a,b): return tuple(a[b[i]] for i in range(4))  # a∘b
def cyc(p):
    seen=set(); t=[]
    for i in range(4):
        if i in seen: continue
        j=i;l=0
        while j not in seen: seen.add(j); j=p[j]; l+=1
        t.append(l)
    return tuple(sorted(t,reverse=True))
ID=tuple(range(4))
def inv(a):
    r=[0]*4
    for i in range(4): r[a[i]]=i
    return tuple(r)
cls={c:[p for p in P if cyc(p)==c] for c in [(1,1,1,1),(2,1,1),(2,2)]}
ind={(1,1,1,1):0,(2,1,1):1,(2,2):2}
def transitive(gens):
    reach={0};ch=True
    while ch:
        ch=False
        for g in gens:
            for x in list(reach):
                if g[x] not in reach: reach.add(g[x]); ch=True
    return len(reach)==4
tot=Counter()
types=[(1,1,1,1),(2,1,1),(2,2)]
for tt in itertools.product(types,repeat=6):
    if sum(ind[t] for t in tt)!=6: continue
    # count orbits under simultaneous conjugation by S4 (not cnt//24, which undercounts covers with automorphisms)
    seen=set()
    for gs in itertools.product(*[cls[t] for t in tt]):
        prod=ID
        for g in gs: prod=mul(prod,g)
        if prod==ID and transitive(gs):
            seen.add(min(tuple(mul(mul(c,g),inv(c)) for g in gs) for c in P))
    if seen: tot[tt]=len(seen)
print(sum(tot.values()), len(tot))
for k,v in sorted(tot.items()): print(k,v)
