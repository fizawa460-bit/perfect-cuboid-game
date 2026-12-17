# centralizer of the symmetric-family monodromy G_Z on a layer
# points [-d,-e,0,e,d,inf]; types = number of transpositions at each point
import random,sys,pickle,math
from collections import Counter
n=int(sys.argv[1]); m=(n-1)//2
types=list(map(int,sys.argv[2:8]))
exec(open('brcore.py').read())
def canon(t):
    # use a point whose type has a unique fixed point: position 0 (-d) has type m
    s0=next(i for i in range(n) if t[0][i]==i)
    lab={s0:0};order=[s0];q=0
    while q<len(order):
        x=order[q];q+=1
        for g in t:
            y=g[x]
            if y not in lab: lab[y]=len(order);order.append(y)
    return tuple(tuple(lab[g[order[i]]] for i in range(n)) for g in t)
assert types[0]==m and types[4]==m
random.seed(int(sys.argv[8]) if len(sys.argv)>8 else 5)
while True:
    gs=[rinv(k) for k in types[:5]]
    pr=I
    for g in gs: pr=mul(pr,g)
    ginf=inv(pr)
    if ctype(ginf)==tuple(sorted([2]*types[5]+[1]*(n-2*types[5]))) and transitive(gs+[ginf]): break
seed=canon(tuple(gs+[ginf]))
pure=[A(j,k) for j in range(6) for k in range(j+1,6)]
X={seed:0};L=[seed];q=0
while q<len(L):
    t=L[q];q+=1
    for w in pure:
        u=canon(word(t,w))
        if u not in X: X[u]=len(L);L.append(u)
    if len(L)>int(__import__('os').environ.get('MAXN','10**9').replace('10**9','1000000000')): print(n,types,'N >',len(L),'skip');sys.exit()
N=len(L)
def winv(w): return [(j,-s) for (j,s) in reversed(w)]
X1=A(3,4)+A(0,1)
R=[(1,1),(2,1),(1,1)]
sym = types[1]==types[3]
gens={'X1':X1,'R':R} if sym else {'X1':X1,'R2':R+R,'RX1R-':R+X1+winv(R)}
P={}
for name,w in gens.items():
    p=[X.get(canon(word(t,w)),-1) for t in L]
    assert -1 not in p, name
    P[name]=p
def mulp(a,b): return [b[a[i]] for i in range(len(a))]
def cyc(p):
    seen=[False]*len(p);c=Counter()
    for i in range(len(p)):
        if seen[i]: continue
        j=i;l=0
        while not seen[j]: seen[j]=True;j=p[j];l+=1
        c[l]+=1
    return dict(sorted(c.items()))
# orbits of G_Z
seen=[-1]*N;orbs=[]
for s in range(N):
    if seen[s]>=0: continue
    st=[s];seen[s]=len(orbs);c=1
    while st:
        x=st.pop()
        for p in P.values():
            y=p[x]
            if seen[y]<0: seen[y]=len(orbs);st.append(y);c+=1
    orbs.append(c)
print(n,types,'sym' if sym else 'nosym','N',N,'G_Z orbits',sorted(orbs),flush=True)
for k,v in P.items(): print(' cyc',k,cyc(v),flush=True)
import os
if os.environ.get('NOPKL'): pass
# extra words
words={'X1':['X1']}
names=list(P)
import itertools
Q={}
for ln in (1,2,3):
    for w in itertools.product(names,repeat=ln):
        q=list(range(N))
        for g in w: q=mulp(q,P[g])
        Q['.'.join(w)]=q
# centralizer: candidates y for image of point 0
cand=list(range(N))
for nm,q in Q.items():
    if q[0]==0: cand=[y for y in cand if q[y]==y]
    # cycle length match
cl={}
def cl0(q,x):
    l=1;j=q[x]
    while j!=x: j=q[j];l+=1
    return l
for nm,q in list(Q.items())[:12]:
    L0=cl0(q,0); cand=[y for y in cand if cl0(q,y)==L0]
print(' candidates',len(cand),flush=True)
if len(orbs)>1:
    # per-orbit centralizer orders
    res=[]
    for oi in range(len(orbs)):
        pts=[x for x in range(N) if seen[x]==oi];idx={x:i for i,x in enumerate(pts)};M=len(pts)
        gl=[[idx[g[x]] for x in pts] for g in P.values()]
        cnt=0;p0=pts[0];cy=[]
        for y0 in pts:
            ok=True
            for nm,q in Q.items():
                if (q[p0]==p0)!=(q[y0]==y0) or cl0(q,p0)!=cl0(q,y0): ok=False;break
            if ok: cy.append(idx[y0])
        for y in cy:
            c=[-1]*M;c[0]=y;st=[0];ok=True
            while st and ok:
                x=st.pop()
                for g in gl:
                    a=g[x];b=g[c[x]]
                    if c[a]<0: c[a]=b;st.append(a)
                    elif c[a]!=b: ok=False;break
            if ok and -1 not in c and len(set(c))==M: cnt+=1
        res.append((M,cnt))
    print(' per-orbit (size, centralizer order)',res,flush=True);sys.exit()
cent=[]
gl=list(P.values())
for y in cand:
    c=[-1]*N;c[0]=y;st=[0];ok=True
    while st and ok:
        x=st.pop()
        for g in gl:
            a=g[x];b=g[c[x]]
            if c[a]<0: c[a]=b;st.append(a)
            elif c[a]!=b: ok=False;break
    if ok and -1 not in c and len(set(c))==N: cent.append(y)
print(' centralizer order',len(cent),flush=True)
0 and pickle.dump((types,L,P),open('cz_%d_%s.pkl'%(n,''.join(map(str,types))),'wb'))
