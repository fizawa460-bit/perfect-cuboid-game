#!/usr/bin/env python3
"""Swap hunt: perturb 12 crit values distinct, apply random half-twist swaps
of crit values, return to B assignment, Newton polish. Look for new theta."""
import os, time
import numpy as np
from mono_own import homB, theta_of
from twist_hunt import load_system
from regroup_hunt2 import track_retry
from regroup_diag3 import polish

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
    if os.path.exists('swap_strict_a1.npy'):
        found=list(np.load('swap_strict_a1.npy'))
        found_sols=list(np.load('swap_strict_sols.npy'))
    print('existing',len(ex),'already found',len(found),flush=True)
    rng=np.random.default_rng(int(os.environ.get('SEED','41')))
    B0=homB(); Wfull=B0[S.ys].astype(complex)
    Wfull/=np.linalg.norm(Wfull,axis=1,keepdims=True)
    Baff=np.array([0,6,1,-1,1j,-1j],complex)
    trials=int(os.environ.get('TRIALS','20'))
    subset=int(os.environ.get('SUBSET','32'))
    wordlen=int(os.environ.get('WORDLEN','4'))
    for trial in range(trials):
        idx=rng.choice(len(U),size=min(subset,len(U)),replace=False)
        Ucur=U[idx].copy()
        v=Baff[S.ys]+0.08*(rng.normal(size=12)+1j*rng.normal(size=12))
        okall=np.ones(len(Ucur),bool); t0=time.time()
        Ucur,ok=track_retry(S,Ucur,Wfull,hom(v)); okall&=ok
        swaps=[]
        for _ in range(wordlen):
            a,b=rng.choice(12,size=2,replace=False)
            swaps.append((int(a),int(b)))
            va,vb=v[a],v[b]
            m=(va+vb)/2; r=(va-vb)/2
            for s in range(1,9):
                ang=np.pi*s/8
                vnext=v.copy()
                vnext[a]=m+r*np.exp(1j*ang)
                vnext[b]=m-r*np.exp(1j*ang)
                Ucur,ok=track_retry(S,Ucur,hom(v),hom(vnext)); okall&=ok
                v=vnext
        Wnear=Wfull+0.01*(rng.normal(size=Wfull.shape)+1j*rng.normal(size=Wfull.shape))
        Wnear/=np.linalg.norm(Wnear,axis=1,keepdims=True)
        Ucur,ok=track_retry(S,Ucur,hom(v),Wnear); okall&=ok
        Ucur,okp=polish(S,Ucur,Wfull); okall&=okp
        new=[]
        for u,o in zip(Ucur,okall):
            if not o: continue
            th=theta_of(S,u)
            if th is None: continue
            p,q,c=S.unpack(u[None]); c=c[0]
            sep=min(abs(c[a]-c[b]) for a in range(12) for b in range(a))
            if sep<5e-4: continue
            if min(abs(th[1]-x) for x in ex+found)>2e-7 and all(abs(th[1]-x)>2e-7 for x in new):
                new.append(th[1]); found_sols.append(u)
        print(f'trial {trial} swaps {swaps} ok {okall.sum()}/{len(Ucur)} new {len(new)} t={time.time()-t0:.1f}s',flush=True)
        for x in new: print('  NEW a1',x,flush=True)
        found+=new
        if found_sols:
            np.save('swap_strict_sols.npy',np.array(found_sols))
            np.save('swap_strict_L.npy',L)
            np.save('swap_strict_a1.npy',np.array(found))
        print(' total found',len(found),flush=True)
        if len(found)>=24: break
    print('done found',len(found))
