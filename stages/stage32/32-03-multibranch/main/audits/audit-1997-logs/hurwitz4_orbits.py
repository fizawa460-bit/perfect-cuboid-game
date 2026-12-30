import itertools
from collections import Counter
P=list(itertools.permutations(range(4)))
def mul(a,b): return tuple(a[b[i]] for i in range(4))
def inv(a):
    r=[0]*4
    for i in range(4): r[a[i]]=i
    return tuple(r)
def cyc(p):
    seen=set(); t=[]
    for i in range(4):
        if i in seen: continue
        j=i;l=0
        while j not in seen: seen.add(j); j=p[j]; l+=1
        t.append(l)
    return tuple(sorted(t,reverse=True))
ID=tuple(range(4))
types=[(1,1,1,1),(2,1,1),(2,2)]
cls={c:[p for p in P if cyc(p)==c] for c in types}
ind={(1,1,1,1):0,(2,1,1):1,(2,2):2}
def transitive(gs):
    reach={0};ch=True
    while ch:
        ch=False
        for g in gs:
            for x in list(reach):
                if g[x] not in reach: reach.add(g[x]); ch=True
    return len(reach)==4
orb=Counter(); floor=Counter(); auts=Counter()
for tt in itertools.product(types,repeat=6):
    if sum(ind[t] for t in tt)!=6: continue
    S=set()
    for gs in itertools.product(*[cls[t] for t in tt]):
        prod=ID
        for g in gs: prod=mul(prod,g)
        if prod==ID and transitive(gs): S.add(gs)
    if not S: continue
    floor[tt]=len(S)//24
    seen=set();n=0
    for gs in S:
        if gs in seen: continue
        n+=1
        o={tuple(mul(mul(h,g),inv(h)) for g in gs) for h in P}
        seen|=o
        if len(o)<24: auts[tt]+=1
    orb[tt]=n
print("floor",sum(floor.values()),"orbits",sum(orb.values()),"with aut",sum(auts.values()))
import pickle
d=pickle.load(open("covers4_final.pkl","rb"))
print("types",len(orb),len(d),"total",sum(len(v) for v in d.values()),"mismatch",[k for k in orb if orb[k]!=len(d.get(k,[]))])
import sys; sys.exit()
for k in orb:
    if orb[k]!=floor[k]: print(k,floor[k],orb[k],auts[k])
