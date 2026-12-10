# pure-braid orbits on a Nielsen class with arbitrary cycle types in S_p.  usage: braidq.py p "2,2,1,1,1;2,2,2,1;4,2,1;2,2,2,1"
import sys, itertools
from collections import Counter
p=int(sys.argv[1]); types=[tuple(int(x) for x in t.split(',')) for t in sys.argv[2].split(';')]
perms=list(itertools.permutations(range(p)))
def ctype(q):
    seen=set(); c=[]
    for x in range(p):
        if x in seen: continue
        l=0; y=x
        while y not in seen: seen.add(y); y=q[y]; l+=1
        c.append(l)
    return tuple(sorted(c,reverse=True))
cls={}
for q in perms: cls.setdefault(ctype(q),[]).append(q)
def comp(a,b): return tuple(a[b[x]] for x in range(p))
def inv(a):
    r=[0]*p
    for x in range(p): r[a[x]]=x
    return tuple(r)
def trans(t):
    seen={0}; st=[0]
    while st:
        x=st.pop()
        for g in t:
            if g[x] not in seen: seen.add(g[x]); st.append(g[x])
    return len(seen)==p
g1=cls[types[0]][0]; tups=[]
for rest in itertools.product(*[cls[t] for t in types[1:-1]]):
    x=g1
    for r in rest: x=comp(x,r)
    last=inv(x)
    if ctype(last)==types[-1] and trans((g1,)+rest+(last,)): tups.append((g1,)+rest+(last,))
cent=[c for c in perms if comp(c,g1)==comp(g1,c)]
conjto={}
for c in perms:
    y=comp(comp(c,g1),inv(c)); conjto.setdefault(y,inv(c))
def canon(t):
    d=conjto[t[0]]; t=[comp(comp(d,g),inv(d)) for g in t]
    return min(tuple(comp(comp(c,g),inv(c)) for g in t) for c in cent)
reps=sorted(set(canon(t) for t in tups)); rid={r:i for i,r in enumerate(reps)}
print('Nielsen classes',len(reps),flush=True)
def sig(t,i):
    t=list(t); a,b=t[i],t[i+1]; t[i],t[i+1]=comp(comp(a,b),inv(a)),a; return t
def sigi(t,i):
    t=list(t); a,b=t[i],t[i+1]; t[i],t[i+1]=b,comp(comp(inv(b),a),b); return t
def A(t,i,j):
    for k in range(j-1,i,-1): t=sig(t,k)
    t=sig(sig(t,i),i)
    for k in range(i+1,j): t=sigi(t,k)
    return t
n=len(types); par=list(range(len(reps)))
def find(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
for r in reps:
    for i in range(n):
        for j in range(i+1,n):
            a,b=find(rid[r]),find(rid[canon(A(list(r),i,j))])
            if a!=b: par[a]=b
print('pure-braid orbits',sorted(Counter(find(i) for i in range(len(reps))).values()))
