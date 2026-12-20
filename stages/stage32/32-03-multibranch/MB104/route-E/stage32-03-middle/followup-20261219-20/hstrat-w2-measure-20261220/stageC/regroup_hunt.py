#!/usr/bin/env python3
"""Regrouping hunt: perturb 12 crit values to distinct, then track to a
random reassignment of crit points to B groups (counts = prof), via random
intermediate values. Look for theta outside known set."""
import os, time
import numpy as np
from mono_own import track_par, theta_of, homB
from twist_hunt import load_system

if __name__=='__main__':
    S,U,L=load_system('mono_sols_111333_polished.npy')
    legs=np.load('mono_legs_111333_polished.npy')
    ex=[]
    for v in legs[:,1]:
        if all(abs(v-k)>1e-6 for k in ex): ex.append(v)
    print('sols',len(U),'existing',len(ex),flush=True)
    rng=np.random.default_rng(int(os.environ.get('SEED','11')))
    B0=homB(); Wfull=B0[S.ys]
    ys=list(S.ys)
    trials=int(os.environ.get('TRIALS','40'))
    subset=int(os.environ.get('SUBSET','64'))
    found=[]; found_sols=[]
    for trial in range(trials):
        idx=rng.choice(len(U),size=min(subset,len(U)),replace=False)
        Ucur=U[idx].copy()
        # perturb crit values distinct
        eps=0.05
        Wpert=Wfull+eps*(rng.normal(size=Wfull.shape)+1j*rng.normal(size=Wfull.shape))
        Wpert=Wpert/np.linalg.norm(Wpert,axis=1,keepdims=True)
        # random reassignment
        assign=np.array(ys)[rng.permutation(len(ys))]
        Wtarget=B0[assign]
        # random intermediate
        z=2.0*(rng.normal(size=len(ys))+1j*rng.normal(size=len(ys)))
        Wmid=np.stack([z,np.ones(len(ys),complex)],-1)
        Wmid=Wmid/np.linalg.norm(Wmid,axis=1,keepdims=True)
        okall=np.ones(len(Ucur),bool); t0=time.time()
        for Wa,Wb in [(Wfull,Wpert),(Wpert,Wmid),(Wmid,Wtarget)]:
            Ucur,ok,st=track_par(S,Ucur,Wa,Wb,h0=0.05)
            okall&=ok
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
