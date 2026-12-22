#!/usr/bin/env python3
"""Collect missing 022233 Nielsen classes: random triangle loops tracking
known covers, identify by Nielsen class (not legs). Polish by Newton at B."""
import numpy as np, itertools, json, time, os, sys
from collections import Counter
from mono_own import System, track_par, homB, theta_of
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

def main():
    prof=[0,2,2,2,3,3]; ys=[y for y in range(6) for _ in range(prof[y])]
    fixed=np.array([0.31+0.17j,-0.52+0.44j,0.13-0.61j])
    EXPECTED=[(2,2,1,1,1),(1,1,1,1,1,1,1),(2,2,2,1),(2,2,1,1,1),(2,2,1,1,1),(2,2,2,1)]

    Uall=np.load('mono_sols_022233.npy')
    kept_idx=np.load('covers022233_kept_idx.npy')
    data=json.load(open('identify022233.json'))
    known={c:int(kept_idx[i]) for i,c in enumerate(data['kept_classes'])}
    U=Uall[kept_idx].copy()
    A=Uall[:200,:16]
    L,_,_,_=np.linalg.lstsq(A,np.ones(len(A)),rcond=None)
    print('L recovery residual',np.abs(Uall[:,:16]@L-1).max(),flush=True)
    S=System(ys,fixed,L)
    B0=homB(); Wfull=B0[ys]

    def polish(U):
        for it in range(6):
            F,J,_=S.FJ(U,np.broadcast_to(Wfull,(len(U),12,2)))
            dx=np.linalg.solve(J,F[:,:,None])[:,:,0]
            U=U-dx
            print(' polish it',it,'max|dx|',np.abs(dx).max(),flush=True)
        return U

    def identify(Usub):
        tr=Tracker(Usub); x0=tr.roots_at(Z0)
        allperms=[]
        for i in range(6):
            x1=tr.track(x0,loop_path(i)); perms,maxd=match_perm(x0,x1); allperms.append(perms)
        out=[]
        for n in range(len(Usub)):
            g=[allperms[i][n] for i in range(6)]
            h=tuple(g[O[k]] for k in range(6))
            if [cyc(x) for x in h]!=EXPECTED:
                out.append(-1); continue
            out.append(index.get(canonical(h),-2))
        return out

    U=polish(U)
    cls=identify(U)
    print('after polish distinct classes',len(set(c for c in cls if c>=0)),'bad',sum(1 for c in cls if c<0),flush=True)
    # rebuild known map from polished
    sols={c:U[i] for i,c in enumerate(cls) if c>=0}
    print('known classes',len(sols),'missing',784-len(sols),flush=True)

    rng=np.random.default_rng(int(os.environ.get('SEED','7')))
    maxloops=int(os.environ.get('LOOPS','25'))
    for loop in range(maxloops):
        if len(sols)>=784: break
        def rnd():
            Wr=B0.copy(); fin=[0,2,3,4,5]
            Wr[fin,0]=B0[fin,0]+2.0*(rng.normal(size=5)+1j*rng.normal(size=5))
            return Wr
        B1,B2=rnd(),rnd()
        Ucur=np.array([sols[c] for c in sorted(sols)])
        U0=Ucur.copy(); okall=np.ones(len(Ucur),bool); t0=time.time()
        for Wa,Wb in [(Wfull,B1[ys]),(B1[ys],B2[ys]),(B2[ys],Wfull)]:
            Ucur,ok,st=track_par(S,Ucur,Wa,Wb); okall&=ok
        if (~okall).any():
            Uf=U0[~okall]; okf=np.ones(len(Uf),bool)
            for Wa,Wb in [(Wfull,B1[ys]),(B1[ys],B2[ys]),(B2[ys],Wfull)]:
                Uf,ok,st=track_par(S,Uf,Wa,Wb,h0=0.005,hmin=1e-9,dmax=1e-2); okf&=ok
            Ucur[~okall]=Uf
            idx=np.nonzero(~okall)[0]; okall[idx[okf]]=True
        cand=polish(Ucur[okall])
        cls=identify(cand)
        new=0
        for i,c in enumerate(cls):
            if c>=0 and c not in sols:
                sols[c]=cand[i]; new+=1
        print(f'loop {loop}: tracked ok {okall.sum()}/{len(U0)} new classes {new} total {len(sols)}/784 t={time.time()-t0:.1f}s',flush=True)
        # save checkpoint
        order=sorted(sols)
        np.save('covers022233_sols.npy',np.array([sols[c] for c in order]))
        np.save('covers022233_order.npy',np.array(order))
        legs=np.array([theta_of(S,sols[c]) for c in order],dtype=object)
        np.save('covers022233_legs.npy',np.array([l if l is not None else [np.nan]*6 for l in legs]))
    print('final classes',len(sols),'missing',sorted(set(range(784))-set(sols)))


if __name__=='__main__':
    main()