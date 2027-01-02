# Class counts (Burnside) for degree-m covers, all crit simple, over 6 ordered points:
# #classes = W + (1/m!) * sum_{h != 1} Fix(h); for a transitive tuple the centralizer is semiregular,
# so only fixed-point-free h with all cycles of equal length contribute. Fix(h) by brute force in C(h).
import itertools, math, pickle, sys
sys.path.insert(0,'/tmp/gg2/fork_gap624')
from hurdp import hurwitz
m=int(sys.argv[1]); d=m
P=list(itertools.permutations(range(d)))
def mul(a,b): return tuple(a[b[i]] for i in range(d))
def inv(a):
    r=[0]*d
    for i in range(d): r[a[i]]=i
    return tuple(r)
def ctype(p):
    seen=set();t=[]
    for i in range(d):
        if i in seen: continue
        j=i;l=0
        while j not in seen: seen.add(j);j=p[j];l+=1
        t.append(l)
    return tuple(sorted(t,reverse=True))
def ntr(p): return sum(1 for i in range(d) if p[i]>i and p[p[i]]==i) if all(p[p[i]]==i for i in range(d)) else -1
def transitive(gs):
    reach={0};ch=True
    while ch:
        ch=False
        for g in gs:
            for x in list(reach):
                if g[x] not in reach: reach.add(g[x]);ch=True
    return len(reach)==d
W=hurwitz(m)
res={}
hs=[]
for L in range(2,d+1):
    if d%L: continue
    h=tuple((i//L)*L+((i%L)+1)%L for i in range(d))   # product of d/L L-cycles
    csize=sum(1 for p in P if ctype(p)==ctype(h))
    C=[p for p in P if mul(p,h)==mul(h,p)]
    byj={}
    for p in C:
        j=ntr(p)
        if j>=0: byj.setdefault(j,[]).append(p)
    hs.append((L,csize,byj))
for js in W:
    extra=0
    for L,csize,byj in hs:
        if any(j not in byj for j in js): continue
        fix=0; ID=tuple(range(d))
        for g5 in itertools.product(*[byj[j] for j in js[:5]]):
            pr=ID
            for g in g5: pr=mul(pr,g)
            last=inv(pr)
            if ntr(last)!=js[5]: continue
            if transitive(g5+(last,)): fix+=1
        extra+=csize*fix
    tot=W[js]+extra/math.factorial(d)
    assert abs(tot-round(tot))<1e-9, (js,tot)
    res[js]=int(round(tot))
print('m',m,'classes',sum(res.values()),'weighted',sum(W.values()),'tuples with Aut',sum(1 for js in W if res[js]!=W[js]))
pickle.dump(res,open(f'/tmp/gg2/fork_gap624/hurcls_js{m}.pkl','wb'))
