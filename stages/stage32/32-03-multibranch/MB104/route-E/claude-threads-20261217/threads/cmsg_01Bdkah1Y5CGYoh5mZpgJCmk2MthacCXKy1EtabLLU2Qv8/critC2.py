import itertools,sys
# B points: 0:0,1:inf,2:1,3:-1,4:i,5:-i ; antipodal pairs (0,1),(2,3),(4,5)
# octahedral rotation group as permutations of 6 vertices
gens=[(0,1,4,5,3,2),  # rotation about 0-inf axis: 1->i->-1->-i ... perm as images
      (2,3,1,0,4,5)]  # rotation about i axis: 0->1->inf->-1
def comp(a,b): return tuple(a[b[k]] for k in range(6))
G={tuple(range(6))}
fr=list(G)
while fr:
    n=[]
    for g in fr:
        for h in gens:
            c=comp(h,g)
            if c not in G: G.add(c); n.append(c)
    fr=n
assert len(G)==24,len(G)
def act(g,a): 
    b=[None]*6
    for k in range(6): b[g[k]]=a[k]
    return tuple(b)
p=int(sys.argv[1]); m=(p-1)//2
seen={}
for a in itertools.product(range(m+1),repeat=6):
    if sum(a)!=2*p-2: continue
    if not any(a[x]==m and a[y]==m for x,y in [(0,1),(2,3),(4,5)]): continue
    orb=min(act(g,a) for g in G)
    if orb in seen: continue
    st=sum(1 for g in G if act(g,a)==a)
    seen[orb]=st
from collections import defaultdict
bym=defaultdict(list)
for o,st in seen.items(): bym[tuple(sorted(o))].append((o,st))
crit=0;tot=0
for ms,L in sorted(bym.items()):
    if len(L)<2: continue
    tot+=1
    from collections import Counter
    c=Counter(st for _,st in L)
    eq=[s for s,k in c.items() if k>=2]
    if eq:
        crit+=1
        if p<=13: print(ms,[(o,st) for o,st in L if c[st]>=2])
print("p",p,"classes",len(seen),"multisets with >=2 classes",tot,"with equal |Sigma|",crit)
