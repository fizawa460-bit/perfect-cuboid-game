# Genus-0 constellations of degree d whose branch cycles are involutions (ramification index <=2),
# total weight sum t_i = 2d-2, product = 1, transitive. Report monodromy group order and fibre types.
import itertools, sys
from collections import Counter
d=int(sys.argv[1])
pts=list(range(d))
def compose(a,b): return tuple(a[b[i]] for i in range(d))  # a after b
idp=tuple(pts)
invs=[]
for p in itertools.permutations(pts):
    if p!=idp and compose(p,p)==idp: invs.append(p)
def wt(p): return sum(1 for i in pts if p[i]!=i)//2
def closure(gens):
    G={idp}; fr=[idp]
    while fr:
        nf=[]
        for g in fr:
            for s in gens:
                h=compose(s,g)
                if h not in G: G.add(h); nf.append(h)
        fr=nf
    return G
def transitive(gens):
    seen={0}; st=[0]
    while st:
        x=st.pop()
        for s in gens:
            y=s[x]
            if y not in seen: seen.add(y); st.append(y)
    return len(seen)==d
res=Counter()
def rec(seq,w,prod):
    if w==2*d-2:
        if prod==idp and transitive(seq):
            G=closure(seq)
            types=tuple(sorted(wt(s) for s in seq))
            res[(len(G),types)]+=1
        return
    for s in invs:
        if w+wt(s)<=2*d-2: rec(seq+[s],w+wt(s),compose(s,prod))
rec([],0,idp)
for (o,t),c in sorted(res.items()): print('|G|=%d  fibre types (number of double points per branch value)=%s  tuples=%d'%(o,t,c))
