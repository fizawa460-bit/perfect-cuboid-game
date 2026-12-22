#!/usr/bin/env python3
import numpy as np, sys, itertools
from collections import Counter
from numeric_covers import solve_batch, canonical_theta
from identify111333 import Tracker, loop_path, match_perm, Z0
TYPE=sys.argv[1]; N=int(sys.argv[2]); SEED=int(sys.argv[3])
O=[3,0,5,2,1,4]; prof=[int(c) for c in TYPE]; ang=[prof[O[k]] for k in range(6)]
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
    s=[0]*7; s[pairs[0][0]]=0;s[pairs[0][1]]=1;s[pairs[1][0]]=2;s[pairs[1][1]]=3
    for i,v in enumerate(fixed): s[v]=4+i
    s=tuple(s);si=inv(s); h=tuple(comp(comp(s,gg),si) for gg in h)
    return min(tuple(comp(comp(t,gg),inv(t)) for gg in h) for t in CENT)
reps=[tuple(tuple(int(ch) for ch in p) for p in line.split()) for line in open(f'nielsen_{TYPE}_reps.txt')]
index={g:i for i,g in enumerate(reps)}
CT={0:(1,)*7,1:(2,1,1,1,1,1),2:(2,2,1,1,1),3:(2,2,2,1)}
EXPECTED=[CT[d] for d in ang]
X,C,res,ys=solve_batch(TYPE,N,seed=SEED,chunk=1000)
ok=np.nonzero(res<1e-11)[0]
print('converged',len(ok),'/',N,flush=True)
U=np.zeros((len(ok),25),complex); U[:,:16]=X[ok]; U[:,16:]=C[ok][:,3:]
legs=[]; keep=[]
for i,u in enumerate(U):
    th=canonical_theta(u[:8],u[8:16])
    if th is not None:
        legs.append(th);keep.append(i)
U=U[keep]; legs=np.array(legs)
print('theta ok',len(U),flush=True)
# identify in chunks
classes=[]
for start in range(0,len(U),500):
    Us=U[start:start+500]; tr=Tracker(Us); x0=tr.roots_at(Z0); allperms=[]
    for i in range(6):
        x1=tr.track(x0,loop_path(i)); perms,maxd=match_perm(x0,x1); allperms.append(perms)
    for n in range(len(Us)):
        g=[allperms[i][n] for i in range(6)]; h=tuple(g[O[k]] for k in range(6))
        if [cyc(x) for x in h]!=EXPECTED: classes.append(-1);continue
        classes.append(index.get(canonical(h),-2))
    print('identified',start+len(Us),'distinct',len(set(c for c in classes if c>=0)),'bad',sum(1 for c in classes if c<0),flush=True)
np.save(f'fresh{TYPE}_sols_{SEED}.npy',U); np.save(f'fresh{TYPE}_legs_{SEED}.npy',legs); np.save(f'fresh{TYPE}_classes_{SEED}.npy',np.array(classes))
known=set(np.load(f'covers{TYPE}_order.npy').tolist())
print('distinct',len(set(c for c in classes if c>=0)),'new vs known',sorted(set(c for c in classes if c>=0)-known))
