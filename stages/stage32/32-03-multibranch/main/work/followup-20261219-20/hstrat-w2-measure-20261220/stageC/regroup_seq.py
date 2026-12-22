#!/usr/bin/env python3
"""Regrouping hunt v3: perturb crit values distinct, move to random
intermediate values, then move crit values one at a time (random order,
detour midpoint) to a random reassignment of B groups."""
import os, time
import numpy as np
from mono_own import track_par, theta_of, homB
from twist_hunt import load_system

def track_retry(S,U,Wa,Wb):
    U0=U.copy()
    U,ok,st=track_par(S,U,Wa,Wb,h0=0.05)
    if (~ok).any():
        Uf,okf,st=track_par(S,U0[~ok],Wa,Wb,h0=0.005,hmin=1e-9,dmax=1e-2)
        U[~ok]=Uf; idx=np.nonzero(~ok)[0]; ok[idx[okf]]=True
    return U,ok

def hom(z):
    W=np.stack([z,np.ones(len(z),complex)],-1)
    return W/np.linalg.norm(W,axis=1,keepdims=True)

if __name__=='__main__':
    S,U,L=load_system('mono_sols_111333_polished.npy')
    legs=np.load('mono_legs_111333_polished.npy')
    ex=[]
    for v in legs[:,1]:
        if all(abs(v-k)>1e-6 for k in ex): ex.append(v)
    found=[]; found_sols=[]
    if os.path.exists('regroup_new_a1.npy'):
        found=list(np.load('regroup_new_a1.npy'))
        found_sols=list(np.load('regroup_new_sols.npy'))
    print('existing',len(ex),'already found',len(found),flush=True)
    rng=np.random.default_rng(int(os.environ.get('SEED','31')))
    B0=homB(); Wfull=B0[S.ys]; ys=list(S.ys)
    Baff=np.array([0,np.inf,1,-1,1j,-1j],complex)
    trials=int(os.environ.get('TRIALS','40'))
    subset=int(os.environ.get('SUBSET','32'))
    for trial in range(trials):
        idx=rng.choice(len(U),size=min(subset,len(U)),replace=False)
        Ucur=U[idx].copy()
        Wpert=Wfull+0.03*(rng.normal(size=Wfull.shape)+1j*rng.normal(size=Wfull.shape))
        Wpert=Wpert/np.linalg.norm(Wpert,axis=1,keepdims=True)
        # random intermediate affine values
        zmid=0.8*(rng.normal(size=12)+1j*rng.normal(size=12))
        assign=np.array(ys)[rng.permutation(12)]
        okall=np.ones(len(Ucur),bool); t0=time.time()
        Ucur,ok=track_retry(S,Ucur,Wfull,Wpert); okall&=ok
        Ucur,ok=track_retry(S,Ucur,Wpert,hom(zmid)); okall&=ok
        zcur=zmid.copy()
        order=rng.permutation(12)
        for k in order:
            target=Baff[assign[k]]
            if np.isinf(target):
                # move to large value in random direction
                zt=8*np.exp(1j*rng.random()*2*np.pi)
                zm=(zcur[k]+zt)/2+0.5j*(zt-zcur[k])*0.3
                for znew in [zm,zt]:
                    znext=zcur.copy(); znext[k]=znew
                    Ucur,ok=track_retry(S,Ucur,hom(zcur),hom(znext)); okall&=ok
                    zcur=znext
                # final: homogeneous to inf
                Wcur=hom(zcur); Wnext=Wcur.copy(); Wnext[k]=B0[1]
                Ucur,ok=track_retry(S,Ucur,Wcur,Wnext); okall&=ok
                zcur[k]=np.inf
            else:
                zm=(zcur[k]+target)/2+0.5j*(target-zcur[k])*(0.3+0.4*rng.random())
                for znew in [zm,target]:
                    znext=zcur.copy(); znext[k]=znew
                    # hom() fails if some zcur inf: replace inf by large
                    zc=np.where(np.isinf(zcur),8+0j,zcur)
                    zn=np.where(np.isinf(znext),8+0j,znext)
                    Wcur=hom(zc); Wnext=hom(zn)
                    for kk in range(12):
                        if np.isinf(zcur[kk]): Wcur[kk]=B0[1]
                        if np.isinf(znext[kk]): Wnext[kk]=B0[1]
                    Ucur,ok=track_retry(S,Ucur,Wcur,Wnext); okall&=ok
                    zcur=znext
        new=[]
        for u,o in zip(Ucur,okall):
            if not o: continue
            th=theta_of(S,u)
            if th is None: continue
            if min(abs(th[1]-v) for v in ex+found)>2e-7 and all(abs(th[1]-v)>2e-7 for v in new):
                new.append(th[1]); found_sols.append(u)
        print(f'trial {trial} ok {okall.sum()}/{len(Ucur)} new {len(new)} t={time.time()-t0:.1f}s',flush=True)
        for v in new: print('  NEW a1',v,flush=True)
        found+=new
        if found_sols:
            np.save('regroup_new_sols.npy',np.array(found_sols))
            np.save('regroup_L.npy',L)
            np.save('regroup_new_a1.npy',np.array(found))
        print(' total found',len(found),flush=True)
        if len(found)>=24: break
    print('done found',len(found))
