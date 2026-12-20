import numpy as np, json, itertools
from twist_hunt import load_system, twist_path, apply_path
from mono_own import theta_of
from identify111333 import Tracker, loop_path, match_perm, cyc
O=[3,0,5,2,1,4]
def comp(a,b): return tuple(a[b[i]] for i in range(7))
def inv(a):
    r=[0]*7
    for i,v in enumerate(a): r[v]=i
    return tuple(r)
def canonical(g):
    a,b=[i for i in range(7) if g[1][i]!=i]
    rest=[i for i in range(7) if i not in (a,b)]
    best=None
    for swap in (0,1):
        for pp in itertools.permutations([2,3,4,5,6]):
            s=[0]*7; s[a]=swap; s[b]=1-swap
            for i,v in zip(rest,pp): s[i]=v
            s=tuple(s); si=inv(s)
            h=tuple(comp(comp(s,gg),si) for gg in g)
            if best is None or h<best: best=h
    return best
reps=[]
for line in open('nielsen_angular_reps.txt'):
    reps.append(tuple(tuple(int(ch) for ch in p) for p in line.split()))
index={g:i for i,g in enumerate(reps)}
km=json.load(open('known_missing_index.json')); missing=set(km['missing']); known_idx=km['known_idx']
data=json.load(open('identify111333_classes.json')); kept=data['kept']
S,U,Lsys=load_system('mono_sols_111333_polished.npy')
legs=np.load('mono_legs_111333_polished.npy')
known_legs=legs[kept]
pre=[1,24,137,195,227,260,316,393,440,448,507,556,581,612,621,624,638,646]
sel=[kept[n] for n in pre]
def identify(Usub):
    tr=Tracker(Usub); x0=tr.roots_at(0.37+0.21j)
    allperms=[]
    for i in range(6):
        x1=tr.track(x0,loop_path(i)); perms,maxd=match_perm(x0,x1); allperms.append(perms)
    out=[]
    for n in range(len(Usub)):
        g=[allperms[i][n] for i in range(6)]
        h=tuple(g[O[k]] for k in range(6))
        out.append(index[canonical(h)])
    return out
for (i,j) in [(3,0),(0,3)]:
  for dirsign in [1,-1]:
    for ang in [0.7,2.1,4.0]:
        path=twist_path(i,j,r=0.3,ang=ang,dirsign=dirsign)
        Uend,ok=apply_path(S,U[sel].copy(),path)
        ids=identify(Uend[ok]) if ok.any() else []
        # legs distance
        newlegs=0; a1new=0
        for u in Uend[ok]:
            th=theta_of(S,u)
            if th is None: continue
            if min(np.linalg.norm(th-kl) for kl in known_legs)>1e-6: newlegs+=1
            if min(abs(th[1]-kl[1]) for kl in known_legs)>1e-6: a1new+=1
        print(f'twist B{i} around B{j} dir={dirsign} ang={ang}: ok {ok.sum()}/{len(sel)} image class idx {ids} in_missing {[x in missing for x in ids]} newlegs {newlegs} newa1 {a1new}',flush=True)
