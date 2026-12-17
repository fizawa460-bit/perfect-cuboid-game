import itertools,sys
from collections import defaultdict,Counter
gens=[(0,1,4,5,3,2),(2,3,1,0,4,5)]
def comp(a,b): return tuple(a[b[k]] for k in range(6))
G={tuple(range(6))};fr=list(G)
while fr:
    n=[]
    for g in fr:
        for h in gens:
            c=comp(h,g)
            if c not in G: G.add(c); n.append(c)
    fr=n
assert len(G)==24
def act(g,a):
    b=[None]*6
    for k in range(6): b[g[k]]=a[k]
    return tuple(b)
def run(p):
    m=(p-1)//2
    cls=defaultdict(set)
    for q in itertools.product(range(m+1),repeat=4):
        if sum(q)!=2*m: continue
        a=(m,m)+q
        orb=min(act(g,a) for g in G)
        cls[tuple(sorted(q))].add(orb)
    out=Counter(); ms=Counter()
    for key,S in cls.items():
        n=len(S)
        if n<2: continue
        c=Counter(key); vals=sorted(c.values())
        if vals==[1,1,1,1]: t='trio'; exp=3
        elif vals==[1,1,2]:
            r=[x for x in c if c[x]==2][0]; a,cc=[x for x in c if c[x]==1]
            t='even' if a%2==0 else 'odd'; exp=2
            assert a%2==cc%2
        elif vals==[2,2]:
            t='cm' if set(key)=={0,m} else 'aarr'; exp=2
        else: t='other'; exp=None
        if n!=exp: print('UNEXPECTED',p,key,n)
        out[t]+=n*(n-1)//2; ms[t]+=1
    return out,ms
for p in [11,13,17,19,23,29,31,37,41]:
    o,ms=run(p)
    tot=sum(o.values())
    print(p,dict(o),'multisets',dict(ms),'total',tot)
