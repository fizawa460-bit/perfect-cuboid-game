#!/usr/bin/env python3
import numpy as np, itertools, sys, json
from collections import deque
TYPE=sys.argv[1]
def comp(a,b): return tuple(a[b[i]] for i in range(7))
def inv(a):
    r=[0]*7
    for i,v in enumerate(a): r[v]=i
    return tuple(r)
H0=(1,0,3,2,4,5,6)
CENT=[s for s in itertools.permutations(range(7)) if comp(comp(s,H0),inv(s))==H0]
def canonical(h):
    pairs=[];fixed=[];seen=[0]*7
    for i in range(7):
        if seen[i]: continue
        if h[0][i]==i: fixed.append(i);seen[i]=1
        else: pairs.append((i,h[0][i]));seen[i]=seen[h[0][i]]=1
    s=[0]*7; s[pairs[0][0]]=0;s[pairs[0][1]]=1;s[pairs[1][0]]=2;s[pairs[1][1]]=3
    for i,v in enumerate(fixed): s[v]=4+i
    s=tuple(s);si=inv(s); h=tuple(comp(comp(s,gg),si) for gg in h)
    return min(tuple(comp(comp(t,gg),inv(t)) for gg in h) for t in CENT)
reps=[tuple(tuple(int(ch) for ch in p) for p in line.split()) for line in open(f'nielsen_{TYPE}_reps.txt')]
index={g:i for i,g in enumerate(reps)}
def sigma(g,i,invflag):
    g=list(g);a,b=g[i],g[i+1]
    if not invflag: g[i]=b; g[i+1]=comp(comp(b,a),inv(b))
    else: g[i]=comp(comp(inv(a),b),a); g[i+1]=a
    return tuple(g)
def apply_word(g,word):
    for i,f in word: g=sigma(g,i,f)
    return index[canonical(g)]
gens=[]
for i in range(6):
    for j in range(i+1,6):
        word=[]
        for t in range(i+1,j): word.append((t,1))
        word += [(i,0),(i,0)]
        for t in range(j-1,i,-1): word.append((t,0))
        gens.append((i,j,word))
        # inverse word
        invword=[(t,1-f) for t,f in reversed(word)]
        gens.append((j,i,invword))  # label swapped to denote inverse direction
print('gens',[(i,j) for i,j,w in gens])
act=np.empty((len(gens),len(reps)),int)
for gi,(i,j,w) in enumerate(gens):
    for n,g in enumerate(reps): act[gi,n]=apply_word(g,w)
    print('gen',gi,i,j,'fixed',int((act[gi]==np.arange(len(reps))).sum()),flush=True)
np.save(f'braid_act_{TYPE}.npy',act)
json.dump([(i,j) for i,j,w in gens],open(f'braid_gens_{TYPE}.json','w'))
known=set(np.load(f'covers{TYPE}_order.npy').tolist())
missing=sorted(set(range(len(reps)))-known)
print('known',len(known),'missing',missing)
# BFS multi-source from known
dist={c:0 for c in known}; prev={}
dq=deque(known)
while dq:
    c=dq.popleft()
    for gi in range(len(gens)):
        d=int(act[gi,c])
        if d not in dist:
            dist[d]=dist[c]+1; prev[d]=(c,gi); dq.append(d)
for m in missing:
    path=[];c=m
    while c in prev:
        p,gi=prev[c]; path.append((p,gi,c));c=p
    path.reverse()
    print('missing',m,'dist',dist.get(m),'path',[(p,gens[gi][:2],d) for p,gi,d in path])
