import itertools
from collections import defaultdict
def mul(a,b): return tuple(a[b[i]] for i in range(len(a)))
def cyc(p):
    seen=set();t=[]
    for i in range(len(p)):
        if i in seen: continue
        j=i;l=0
        while j not in seen: seen.add(j); j=p[j]; l+=1
        t.append(l)
    return tuple(sorted(t,reverse=True))
def gen(gs,d):
    G={tuple(range(d))};fr=list(G)
    while fr:
        nf=[]
        for g in fr:
            for s in gs:
                h=mul(s,g)
                if h not in G: G.add(h); nf.append(h)
        fr=nf
    return G
def trans(gs,d):
    r={0};ch=True
    while ch:
        ch=False
        for g in gs:
            for x in list(r):
                if g[x] not in r: r.add(g[x]); ch=True
    return len(r)==d
for d in (3,4,5):
    P=list(itertools.permutations(range(d)))
    inv=[p for p in P if mul(p,p)==tuple(range(d)) and p!=tuple(range(d))]
    w=lambda p: d-len(cyc(p))
    res=defaultdict(set)
    target=2*d-2
    # multisets of involutions with total weight target, product 1 in some order -> enumerate sequences
    def rec(seq,tw):
        if tw==target:
            prod=tuple(range(d))
            for g in seq: prod=mul(prod,g)
            if prod==tuple(range(d)) and trans(seq,d):
                G=gen(seq,d)
                res[len(G)].add(tuple(sorted(w(g) for g in seq)))
            return
        for g in inv:
            if tw+w(g)<=target: rec(seq+[g],tw+w(g))
    rec([],0)
    print(d,{k:sorted(v) for k,v in res.items()})
