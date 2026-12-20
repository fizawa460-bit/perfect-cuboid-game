#!/usr/bin/env python3
"""Collect the 24 missing 111333 covers via numeric twists of known covers
whose Nielsen class maps into the missing set under A_ij (angular basis).
Identification by Nielsen tuple (identify111333), NOT by theta (theta_of
filter |a0|,|b0|>=1e-13 discards exactly these covers: b0 ~ 1e-14).
"""
import numpy as np, json, itertools, time
from twist_hunt import load_system, twist_path, W_of, Bvals
from mono_own import track, homB
from numeric_covers import canonical_theta
from identify111333 import Tracker, loop_path, match_perm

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
legs=np.load('mono_legs_111333_polished.npy'); known_legs=legs[kept]

def sigma(g,i,invflag=False):
    g=list(g); a,b=g[i],g[i+1]
    if not invflag: g[i]=b; g[i+1]=comp(comp(b,a),inv(b))
    else: g[i]=comp(comp(inv(a),b),a); g[i+1]=a
    return tuple(g)
def apply_word(g,word):
    for i,f in word: g=sigma(g,i,f)
    return index[canonical(g)]
def Aword(i,j):
    return [(t,True) for t in range(i+1,j)]+[(i,False),(i,False)]+[(t,False) for t in range(j-1,i,-1)]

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

def apply_path_retry(S,U,path):
    okall=np.ones(len(U),bool); Wprev=W_of(Bvals); Ucur=U.copy()
    for vals in path:
        Wnext=W_of(vals)
        Ucur,ok,st=track(S,Ucur,Wprev,Wnext,h0=0.05)
        okall&=ok; Wprev=Wnext
    if (~okall).any():
        Uf=U[~okall].copy(); okf=np.ones(len(Uf),bool); Wprev=W_of(Bvals)
        for vals in path:
            Wnext=W_of(vals)
            Uf,ok,st=track(S,Uf,Wprev,Wnext,h0=0.005,hmin=1e-9,dmax=1e-2)
            okf&=ok; Wprev=Wnext
        Ucur[~okall]=Uf
        idx=np.nonzero(~okall)[0]; okall[idx[okf]]=True
    return Ucur,okall

def polish(u,iters=8):
    W=homB()[S.ys]
    u=u.copy()
    for _ in range(iters):
        F,J,_=S.FJ(u[None],W[None])
        dx=np.linalg.solve(J[0],F[0]); u=u-dx
        if np.linalg.norm(dx)<1e-14: break
    F,J,_=S.FJ(u[None],W[None])
    return u,np.linalg.norm(F)

collected={}  # class idx -> dict
t0=time.time()
for (i,j) in [(i,j) for i in range(6) for j in range(i+1,6)]:
    if len(collected)>=24: break
    pre=[n for n,idx in enumerate(known_idx) if apply_word(reps[idx],Aword(i,j)) in missing]
    sel=[kept[n] for n in pre]
    Bi,Bj=O[i],O[j]
    if np.isinf(Bvals[Bi]) or np.isinf(Bvals[Bj]):
        print(f'A{i}{j} involves inf, skip numeric twist',flush=True); continue
    for (a,b) in [(Bi,Bj),(Bj,Bi)]:
        for dirsign in [-1,1]:
            if len(collected)>=24: break
            path=twist_path(a,b,r=0.3,ang=2.1,dirsign=dirsign)
            Uend,ok=apply_path_retry(S,U[sel].copy(),path)
            if not ok.any(): continue
            ids=identify(Uend[ok])
            new=0
            for u,cid in zip(Uend[ok],ids):
                if cid in missing and cid not in collected:
                    up,res=polish(u)
                    # re-identify after polish
                    cid2=identify(up[None])[0]
                    p,q,cc=S.unpack(up[None])
                    th=canonical_theta(p[0],q[0])
                    collected[cid]={'u':up,'residual':float(res),'class_after_polish':int(cid2),
                                    'legs':None if th is None else [complex(x) for x in th],
                                    'source':f'twist B{a} around B{b} dir={dirsign}'}
                    new+=1
            print(f'A{i}{j} twist B{a} around B{b} dir={dirsign}: ok {ok.sum()}/{len(sel)} new missing {new} collected {len(collected)}/24 t={time.time()-t0:.0f}s',flush=True)
print('collected',len(collected),'of 24; missing still',sorted(missing-set(collected)))
# verify legs distinct
alllegs=list(known_legs)
for cid in sorted(collected):
    th=np.array(collected[cid]['legs'])
    d=min(np.linalg.norm(th-kl) for kl in alllegs)
    print(f'class {cid}: residual {collected[cid]["residual"]:.2e} class_after_polish {collected[cid]["class_after_polish"]} legs min dist to known+collected {d:.3e} a1 {th[1]} a2 {th[0]} b0 {th[5]:.2e} src {collected[cid]["source"]}')
    alllegs.append(th)
np.save('missing24_sols.npy',np.array([collected[c]['u'] for c in sorted(collected)]))
np.save('missing24_legs.npy',np.array([collected[c]['legs'] for c in sorted(collected)]))
with open('missing24_info.json','w') as f:
    json.dump({str(c):{'residual':collected[c]['residual'],'class_after_polish':collected[c]['class_after_polish'],
                       'source':collected[c]['source']} for c in collected},f,indent=1)
print('saved missing24_sols.npy missing24_legs.npy missing24_info.json')
