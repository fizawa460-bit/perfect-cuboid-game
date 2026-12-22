import itertools, sys
from collections import Counter
def cycles(p):
    n=len(p);s=set();C=[]
    for i in range(n):
        if i in s: continue
        c=[];j=i
        while j not in s: s.add(j);c.append(j);j=p[j]
        C.append(c)
    return C
def comp(p,q): return tuple(p[q[i]] for i in range(len(p)))
def inv(p):
    r=[0]*len(p)
    for i,x in enumerate(p): r[x]=i
    return tuple(r)
def ok(p,phi):
    c=[len(x) for x in cycles(p)]
    return all(l in (1,2,4) for l in c) and c.count(1)==phi
def trans(gs,n):
    s={0};st=[0]
    while st:
        x=st.pop()
        for g in gs:
            if g[x] not in s: s.add(g[x]);st.append(g[x])
    return len(s)==n
nu=[int(x) for x in sys.argv[1:]]; n=sum(nu); phi=n%2; t=len(nu)-2+phi
P=[0]*n;s=0;cyc=[0]*n
for k,L in enumerate(nu):
    for j in range(L): P[s+j]=s+(j+1)%L; cyc[s+j]=k
    s+=L
P=tuple(P)
stats=Counter()
for X1 in itertools.permutations(range(n)):
    if not ok(X1,phi): continue
    X2=comp(inv(X1),P)
    if not ok(X2,phi): continue
    c1=[c for c in cycles(X1) if len(c)==4]; c2=[c for c in cycles(X2) if len(c)==4]
    if len(c1)+len(c2)!=t or not trans([X1,X2],n): continue
    f1=[c[0] for c in cycles(X1) if len(c)==1][0]; f2=[c[0] for c in cycles(X2) if len(c)==1][0]
    if cyc[f1]==cyc[f2]: continue
    d1=[[(c[0],c[2]),(c[1],c[3])] for c in c1]; d2=[[(c[0],c[2]),(c[1],c[3])] for c in c2]
    for ch in itertools.product((0,1),repeat=t):
        D1=[d1[i][ch[i]] for i in range(len(d1))]; D2=[d2[i][ch[len(d1)+i]] for i in range(len(d2))]
        pts=[x for d in D1+D2 for x in d]
        if len(set(pts))<len(pts):
            # describe overlap: shared points; distance info
            sh=[x for x in set(pts) if pts.count(x)>1]
            same=any(set(a)==set(b) for a in D1 for b in D2)
            # is shared point adjacent (X1 or X2 2-cycle partner) chain to fixed point? compute path from shared point
            stats[(len(sh),same)]+=1
print(nu,"overlap kinds (#shared points, same diagonal):",dict(stats))
