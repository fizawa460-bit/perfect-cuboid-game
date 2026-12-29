# M12 in its 12-point action: involution classes, and legs of type (4,4,4,4,6) [four 1^4 2^4 + one 2^6, product 1].
import sys, os
from collections import Counter, defaultdict
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ss import schreier_sims, mul, inv
def cyc(pts, n, cycles):
    p=list(range(n))
    for c in cycles:
        for i in range(len(c)): p[c[i]]=c[(i+1)%len(c)]
    return tuple(p)
n=12
# points 1..12 -> 0..11 ; generators (Wikipedia/ATLAS-style): (1..11), (3 7 11 8)(4 10 5 6), (1 12)(2 11)(3 6)(4 8)(5 9)(7 10)
A=cyc(None,n,[[i-1 for i in range(1,12)]])
B=cyc(None,n,[[2,6,10,7],[3,9,4,5]])
C=cyc(None,n,[[0,11],[1,10],[2,5],[3,7],[4,8],[6,9]])
gens=[A,B,C]
o=schreier_sims(gens,n)[0]; print('order',o); assert o==95040
# enumerate all elements
idp=tuple(range(n)); E={idp}; q=[idp]
for x in q:
    for g in gens:
        y=mul(x,g)
        if y not in E: E.add(y); q.append(y)
print('enumerated',len(E))
def ctype(p):
    seen=[0]*n; L=[]
    for x in range(n):
        if not seen[x]:
            l=0;y=x
            while not seen[y]: seen[y]=1;y=p[y];l+=1
            L.append(l)
    return tuple(sorted(L))
ct=Counter(ctype(p) for p in E)
for k,v in sorted(ct.items()): print('  cycle type',k,'count',v)
inv2=[p for p in E if p!=idp and mul(p,p)==idp]
I44=[p for p in inv2 if ctype(p)==(1,1,1,1,2,2,2,2)]
I6=[p for p in inv2 if ctype(p)==(2,)*6]
print('involutions 1^4 2^4:',len(I44),' 2^6:',len(I6))
# tuples (g1,g2,g3,g4,g5) with g1..g4 in 1^4 2^4, g5 = fixed rep of 2^6, g1 g2 g3 g4 g5 = 1  (order irrelevant for counts)
g5=I6[0]; cent=sum(1 for p in E if mul(p,g5)==mul(g5,p)); print('|C(g5)|',cent)
D=defaultdict(list)
for a in I44:
    for b in I44: D[mul(a,b)].append((a,b))
g5i=inv(g5); T=0; tups=[]
for c in I44:
    for d in I44:
        need=inv(mul(mul(c,d),g5))   # g1g2 = (g3 g4 g5)^{-1}
        for (a,b) in D.get(need,()):
            T+=1; tups.append((a,b,c,d,g5))
print('tuples with product 1 (g5 fixed):',T, ' -> all tuples',T*len(I6))
def transitive(g):
    s={0};q=[0]
    for x in q:
        for h in g:
            if h[x] not in s: s.add(h[x]); q.append(h[x])
    return len(s)==n
Cg5=[p for p in E if mul(p,g5)==mul(g5,p)]
seen=set(); reps=[]
for t in tups:
    if t in seen: continue
    reps.append(t)
    for s in Cg5:
        si=inv(s); seen.add(tuple(mul(mul(si,x),s) for x in t))
print('C(g5)-orbits of tuples:',len(reps))
orders=Counter(); weight=Counter(); example=None
for t in reps:
    o=schreier_sims(list(t),n)[0] if transitive(t) else 'intrans'
    orders[o]+=1
    if o==95040 and example is None: example=t
print('generated groups, per C(g5)-orbit:',dict(orders))
gen=orders.get(95040,0)
print('legs with Mon=M12 for this type (classes up to S12-conjugation; C_S12(M12)=1, N_S12(M12)=M12):',gen)
if example:
    print('example (0-based images):'); [print('  ',x, ctype(x)) for x in example]
    pr=idp
    for x in example: pr=mul(pr,x)
    print('  product==id', pr==idp)
