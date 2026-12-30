# M11 in its transitive 12-point action (found as a transitive subgroup of order 7920 of M12), all cycle types (exhaustive);
# M24: order check and cycle types of involutions (random sampling -> 数値).
import sys, os, random
from collections import Counter
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ss import schreier_sims, mul, inv
def cyc(n,cycles):
    p=list(range(n))
    for c in cycles:
        for i in range(len(c)): p[c[i]]=c[(i+1)%len(c)]
    return tuple(p)
def ctype(p):
    n=len(p); seen=[0]*n; L=[]
    for x in range(n):
        if not seen[x]:
            l=0;y=x
            while not seen[y]: seen[y]=1;y=p[y];l+=1
            L.append(l)
    return tuple(sorted(L))
def porder(p):
    from math import lcm
    o=1
    for l in ctype(p): o=lcm(o,l)
    return o
def transitive(g,n):
    s={0};q=[0]
    for x in q:
        for h in g:
            if h[x] not in s: s.add(h[x]); q.append(h[x])
    return len(s)==n
def elements(gens,n):
    idp=tuple(range(n)); E={idp}; q=[idp]
    for x in q:
        for g in gens:
            y=mul(x,g)
            if y not in E: E.add(y); q.append(y)
    return E
n=12
M12=[cyc(12,[list(range(11))]),cyc(12,[[2,6,10,7],[3,9,4,5]]),cyc(12,[[0,11],[1,10],[2,5],[3,7],[4,8],[6,9]])]
E=list(elements(M12,12)); random.seed(7)
inv2=[p for p in E if porder(p)==2]; ord4=[p for p in E if porder(p)==4]
found=None
for t in range(20000):
    a=random.choice(inv2); b=random.choice(ord4)
    if porder(mul(a,b))!=11: continue
    if not transitive([a,b],12): continue
    o=schreier_sims([a,b],12)[0]
    if o==7920: found=(a,b); break
print('transitive M11 <= M12 found:',found is not None)
M11=elements(list(found),12); print('|M11|',len(M11))
for k,v in sorted(Counter(ctype(p) for p in M11).items()): print('  M11(12pt) cycle type',k,v)
# M24 (points 0..22, 23=inf): (0 1 ... 22), (2 16 9 6 8)(3 12 13 18 4)(7 17 10 11 22)(14 19 21 20 15), (0 inf)(1 22)(2 11)(3 15)(4 17)(5 9)(6 19)(7 13)(8 20)(10 16)(12 21)(14 18)
I=23
G24=[cyc(24,[list(range(23))]), cyc(24,[[2,16,9,6,8],[3,12,13,18,4],[7,17,10,11,22],[14,19,21,20,15]]),
     cyc(24,[[0,I],[1,22],[2,11],[3,15],[4,17],[5,9],[6,19],[7,13],[8,20],[10,16],[12,21],[14,18]])]
o=schreier_sims(G24,24)[0]; print('|M24| computed',o, o==244823040)
# random elements by product replacement, involution powers
st=list(G24)*3; inv_types=Counter(); all_types=Counter()
for it in range(60000):
    i,j=random.sample(range(len(st)),2); st[i]=mul(st[i],st[j]) if random.random()<.5 else mul(st[j],st[i])
    if it<200: continue
    g=st[i]; od=porder(g); all_types[ctype(g)]+=1
    if od%2==0:
        h=g
        e=od//2; r=tuple(range(24))
        # h^e
        base=g; r=tuple(range(24))
        while e:
            if e&1: r=mul(r,base)
            base=mul(base,base); e>>=1
        inv_types[ctype(r)]+=1
print('M24 involution cycle types seen (powers of random elts):',dict(inv_types))
print('M24 distinct cycle types seen among random elts:',len(all_types))
