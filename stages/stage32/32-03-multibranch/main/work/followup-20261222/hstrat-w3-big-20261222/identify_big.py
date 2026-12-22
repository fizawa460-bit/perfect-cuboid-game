#!/usr/bin/env python3
import numpy as np, itertools, json, sys
from collections import Counter
from identify111333 import Tracker, loop_path, match_perm, Z0
TYPE=sys.argv[1]
O=[3,0,5,2,1,4]
prof=[int(c) for c in TYPE]
ang=[prof[O[k]] for k in range(6)]
def comp(a,b): return tuple(a[b[i]] for i in range(7))
def inv(a):
    r=[0]*7
    for i,v in enumerate(a): r[v]=i
    return tuple(r)
def cyc(a):
    seen=[0]*7;lens=[]
    for i in range(7):
        if not seen[i]:
            j=i;l=0
            while not seen[j]: seen[j]=1;j=a[j];l+=1
            lens.append(l)
    return tuple(sorted(lens,reverse=True))
H0=(1,0,3,2,4,5,6)
CENT=[s for s in itertools.permutations(range(7)) if comp(comp(s,H0),inv(s))==H0]
def canonical(h):
    pairs=[];fixed=[];seen=[0]*7
    for i in range(7):
        if seen[i]: continue
        if h[0][i]==i: fixed.append(i);seen[i]=1
        else: pairs.append((i,h[0][i]));seen[i]=seen[h[0][i]]=1
    if len(pairs)!=2 or len(fixed)!=3: return None
    s=[0]*7
    s[pairs[0][0]]=0;s[pairs[0][1]]=1;s[pairs[1][0]]=2;s[pairs[1][1]]=3
    for i,v in enumerate(fixed): s[v]=4+i
    s=tuple(s);si=inv(s)
    h=tuple(comp(comp(s,gg),si) for gg in h)
    return min(tuple(comp(comp(t,gg),inv(t)) for gg in h) for t in CENT)
reps=[tuple(tuple(int(ch) for ch in p) for p in line.split()) for line in open(f'nielsen_{TYPE}_reps.txt')]
index={g:i for i,g in enumerate(reps)}
print(TYPE,'ang prof',ang,'reps',len(reps),'reps not canonical',sum(1 for g in reps if canonical(g)!=g),flush=True)
U=np.load(f'mono_sols_{TYPE}.npy'); L=np.load(f'mono_legs_{TYPE}.npy')
print('covers',U.shape,'legs',L.shape,flush=True)
tr=Tracker(U); x0=tr.roots_at(Z0)
allperms=[]
for i in range(6):
    x1=tr.track(x0,loop_path(i)); perms,maxd=match_perm(x0,x1); allperms.append(perms)
    print(f'B index {i} cycle types {Counter(cyc(p) for p in perms)} maxdist {maxd:.2e}',flush=True)
CT={0:(1,)*7,1:(2,1,1,1,1,1),2:(2,2,1,1,1),3:(2,2,2,1)}
EXPECTED=[CT[d] for d in ang]
classes=[];bad=[]
for n in range(len(U)):
    g=[allperms[i][n] for i in range(6)]
    h=tuple(g[O[k]] for k in range(6))
    if [cyc(x) for x in h]!=EXPECTED:
        bad.append(n);classes.append(-1);continue
    c=index.get(canonical(h),-2)
    if c<0: bad.append(n)
    classes.append(c)
print('bad',len(bad),bad[:20])
print('distinct classes',len(set(c for c in classes if c>=0)),'missing',len(set(range(len(reps)))-set(classes)))
print('missing list',sorted(set(range(len(reps)))-set(classes))[:50])
cnt=Counter(c for c in classes if c>=0)
print('multiplicity dist',Counter(cnt.values()))
kept={}
for n,c in enumerate(classes):
    if c<0: continue
    if c not in kept or np.linalg.norm(L[n])<np.linalg.norm(L[kept[c]]): kept[c]=n
order=sorted(kept); kept_idx=[kept[c] for c in order]
np.save(f'covers{TYPE}_kept_idx.npy',np.array(kept_idx))
np.save(f'covers{TYPE}_classes.npy',np.array(classes))
np.save(f'covers{TYPE}_sols.npy',U[kept_idx])
np.save(f'covers{TYPE}_legs.npy',L[kept_idx])
np.save(f'covers{TYPE}_order.npy',np.array(order))
json.dump({'kept_idx':kept_idx,'classes':classes,'kept_classes':order},open(f'identify{TYPE}.json','w'))
Lk=L[kept_idx]
for idx,name in [(0,'a2'),(1,'a1'),(2,'a0'),(3,'b2'),(4,'b1'),(5,'b0')]:
    v=Lk[:,idx]
    dm=min(abs(v[i]-v[j]) for i in range(len(v)) for j in range(i)) if len(v)>1 else None
    print(name,'minpair',dm,'maxabs',np.abs(v).max(),'minabs',np.abs(v).min())
