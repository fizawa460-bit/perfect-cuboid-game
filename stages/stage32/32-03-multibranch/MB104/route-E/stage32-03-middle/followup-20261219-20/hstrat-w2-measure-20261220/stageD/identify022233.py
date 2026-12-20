#!/usr/bin/env python3
"""Identify Nielsen classes of numeric 022233 covers; dedup 852 -> classes.
Angular order O=[3,0,5,2,1,4], angular prof [2,0,3,2,2,3].
Canonical form matches nielsen022233.c: conjugate h0 to (01)(23), then
min over centralizer of (01)(23)."""
import numpy as np, itertools, json
from collections import Counter
from identify111333 import Tracker, loop_path, match_perm, Z0

O=[3,0,5,2,1,4]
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
CENT=[s for s in itertools.permutations(range(7))
      if comp(comp(s,H0),inv(s))==H0]
print('centralizer',len(CENT))
def canonical(h):
    # conjugate h[0] (double transp) to H0
    pairs=[];fixed=[];seen=[0]*7
    for i in range(7):
        if seen[i]: continue
        if h[0][i]==i: fixed.append(i);seen[i]=1
        else: pairs.append((i,h[0][i]));seen[i]=seen[h[0][i]]=1
    assert len(pairs)==2 and len(fixed)==3, h[0]
    s=[0]*7
    s[pairs[0][0]]=0;s[pairs[0][1]]=1;s[pairs[1][0]]=2;s[pairs[1][1]]=3
    for i,v in enumerate(fixed): s[v]=4+i
    s=tuple(s);si=inv(s)
    h=tuple(comp(comp(s,gg),si) for gg in h)
    best=None
    for t in CENT:
        ti=inv(t)
        hh=tuple(comp(comp(t,gg),ti) for gg in h)
        if best is None or hh<best: best=hh
    return best

reps=[]
for line in open('nielsen022233_reps.txt'):
    reps.append(tuple(tuple(int(ch) for ch in p) for p in line.split()))
index={g:i for i,g in enumerate(reps)}
print('reps',len(reps))
# gate: reps are canonical fixed points
bad=sum(1 for g in reps if canonical(g)!=g)
print('reps not canonical:',bad)

U=np.load('mono_sols_022233.npy'); L=np.load('mono_legs_022233.npy')
tr=Tracker(U); x0=tr.roots_at(Z0)
allperms=[]
for i in range(6):
    x1=tr.track(x0,loop_path(i)); perms,maxd=match_perm(x0,x1); allperms.append(perms)
    print(f'B index {i} cycle types {Counter(cyc(p) for p in perms)} maxdist {maxd:.2e}',flush=True)
classes=[];tuples=[];bad=[]
EXPECTED=[(2,2,1,1,1),(1,1,1,1,1,1,1),(2,2,2,1),(2,2,1,1,1),(2,2,1,1,1),(2,2,2,1)]
for n in range(len(U)):
    g=[allperms[i][n] for i in range(6)]
    h=tuple(g[O[k]] for k in range(6))
    if [cyc(x) for x in h]!=EXPECTED:
        bad.append(n); classes.append(-1); tuples.append(h); continue
    c=index.get(canonical(h),-2)
    if c<0: bad.append(n)
    tuples.append(h); classes.append(c)
print('bad covers (wrong cycle type / not in reps):',len(bad),bad)
print('covers',len(U),'distinct classes',len(set(c for c in classes if c>=0)))
print('missing classes',sorted(set(range(len(reps)))-set(classes)))
cnt=Counter(c for c in classes if c>=0)
print('class multiplicity dist',Counter(cnt.values()))
# product relation check angular: h5..h0 = id ?
ident=tuple(range(7))
def prod(g):
    p=ident
    for k in range(6): p=comp(g[k],p)
    return p
print('product h5..h0 identity:',sum(1 for h in tuples if prod(h)==ident),'/',len(tuples))
# choose one representative cover per class: smallest legs norm (best conditioned?)
kept={}
for n,c in enumerate(classes):
    if c<0: continue
    if c not in kept or np.linalg.norm(L[n])<np.linalg.norm(L[kept[c]]):
        kept[c]=n
kept_idx=[kept[c] for c in sorted(kept)]
print('kept',len(kept_idx))
np.save('covers022233_kept_idx.npy',np.array(kept_idx))
np.save('covers022233_classes.npy',np.array(classes))
with open('identify022233.json','w') as f:
    json.dump({'kept_idx':kept_idx,'classes':classes,
               'kept_classes':sorted(kept)},f)
# legs separation among kept
Lk=L[kept_idx]
dmin=1e9;arg=None
for i in range(len(Lk)):
    d=np.linalg.norm(Lk-Lk[i],axis=1); d[i]=1e9
    j=np.argmin(d)
    if d[j]<dmin: dmin=d[j];arg=(i,int(j))
print('kept legs min pairwise dist',dmin,arg)
for idx,name in [(0,'a2'),(1,'a1'),(2,'a0'),(3,'b2'),(4,'b1'),(5,'b0')]:
    v=Lk[:,idx]; dm=min(abs(v[i]-v[j]) for i in range(len(v)) for j in range(i))
    print(name,'min pairwise',dm,'max abs',np.abs(v).max(),'min abs',np.abs(v).min())
