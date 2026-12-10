# Nielsen classes of degree-p legs (local monodromy = product of k disjoint transpositions
# at each point of B = (0, inf, 1, -1, i, -i)), and pure-braid orbits (= components of the
# Hurwitz space over the ordered configuration space).  usage: python3 braid7.py p TYPE
import sys, itertools, numpy as np
from collections import Counter
p=int(sys.argv[1]); T=[int(c) for c in sys.argv[2]]
assert sum(T)==2*p-2
perms=list(itertools.permutations(range(p))); idx={q:i for i,q in enumerate(perms)}
N=len(perms); P=np.array(perms,dtype=np.int8)
# mul[a,b] = a∘b  (apply b first, then a)
mul=np.empty((N,N),dtype=np.int32)
for a in range(N):
    comp=P[a][P]              # comp[b][x] = a[b[x]]
    key=np.zeros(N,dtype=np.int64)
    for x in range(p): key=key*p+comp[:,x]
    mul[a]=key
# map key->index
keys=np.zeros(N,dtype=np.int64)
for x in range(p): keys=keys*p+P[:,x]
order=np.argsort(keys); mul=order[np.searchsorted(keys[order],mul)]
inv=np.empty(N,dtype=np.int32)
e=idx[tuple(range(p))]
for a in range(N): inv[a]=np.where(mul[a]==e)[0][0] if False else 0
inv=np.argmax(mul==e,axis=1)
def ntr(q): # number of 2-cycles if involution-type product of disjoint transpositions else -1
    q=perms[q]; c=0
    for x in range(p):
        if q[x]!=x:
            if q[q[x]]!=x: return -1
            c+=1
    return c//2
cls=np.array([ntr(a) for a in range(N)])
pts=[k for k in T if k>0]; labels=[n for n,k in zip(['0','inf','1','-1','i','-1i'],T) if k>0]
n=len(pts)
C=[np.where(cls==k)[0] for k in pts]
# enumerate tuples g1...gn with product g1∘g2∘...∘gn = e, g1 fixed rep
a0=C[0][0]
tups=[]
for rest in itertools.product(*C[1:-1]):
    x=a0
    for r in rest: x=mul[x,r]
    last=inv[x]
    if cls[last]==pts[-1]: tups.append((a0,)+rest+(last,))
tups=np.array(tups,dtype=np.int32)
# transitivity
def transitive(t):
    seen={0}; st=[0]
    while st:
        x=st.pop()
        for g in t:
            y=perms[g][x]
            if y not in seen: seen.add(y); st.append(y)
    return len(seen)==p
tups=np.array([t for t in tups if transitive(t)])
cent=[c for c in range(N) if mul[c,a0]==mul[a0,c]]
conjto={}
for c in range(N):
    y=int(mul[mul[c,a0],inv[c]])  # c a0 c^-1 = y  -> inv[c] maps y to a0
    conjto.setdefault(y,int(inv[c]))
def canon(t):
    best=None; d=conjto[int(t[0])]
    t=[int(mul[mul[d,g],inv[d]]) for g in t]
    for c in cent:
        ci=inv[c]; u=tuple(int(mul[mul[c,g],ci]) for g in t)
        if best is None or u<best: best=u
    return best
reps=sorted(set(canon(t) for t in tups))
print(labels, 'Nielsen classes (mod conj):',len(reps))
rid={r:i for i,r in enumerate(reps)}
def sig(t,i,s=1):
    t=list(t); a,b=t[i],t[i+1]
    if s==1: t[i],t[i+1]=int(mul[mul[a,b],inv[a]]),a
    else:    t[i],t[i+1]=b,int(mul[mul[inv[b],a],b])
    return t
for t in reps[:50]:   # sanity: product preserved
    u=sig(sig(t,0),0,-1); assert tuple(u)==t
def A(t,i,j):
    for k in range(j-1,i,-1): t=sig(t,k)
    t=sig(sig(t,i),i)
    for k in range(i+1,j): t=sig(t,k,-1)
    return t
par=list(range(len(reps)))
def find(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
for r in reps:
    for i in range(n):
        for j in range(i+1,n):
            u=canon(A(list(r),i,j)); a,b=find(rid[r]),find(rid[u])
            if a!=b: par[a]=b
comp=Counter(find(i) for i in range(len(reps)))
print('pure-braid orbit sizes:',sorted(comp.values()))
