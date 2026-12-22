#!/usr/bin/env python3
"""Random words in full twists A_ij, tracking known covers, hunting new theta.
Retry tracking failures with smaller step. Distance threshold 2e-7 (min sep
among known distinct a1 is 2.7e-6)."""
import sys, os, time
import numpy as np
from mono_own import System, track_par, theta_of
from twist_hunt import load_system, twist_path, W_of, Bvals

def apply_path_retry(S,U,path):
    okall=np.ones(len(U),bool)
    Wprev=W_of(Bvals)
    for vals in path:
        Wnext=W_of(vals)
        U0=U.copy()
        U,ok,st=track_par(S,U,Wprev,Wnext,h0=0.05)
        if (~ok).any():
            Uf,okf,st=track_par(S,U0[~ok],Wprev,Wnext,h0=0.005,hmin=1e-9,dmax=1e-2)
            U[~ok]=Uf
            idx=np.nonzero(~ok)[0]; ok[idx[okf]]=True
        okall&=ok
        Wprev=Wnext
    return U,okall

if __name__=='__main__':
    S,U,L=load_system('mono_sols_111333_polished.npy')
    legs=np.load('mono_legs_111333_polished.npy')
    ex=[]
    for v in legs[:,1]:
        if all(abs(v-k)>1e-6 for k in ex): ex.append(v)
    print('sols',len(U),'existing distinct',len(ex),flush=True)
    rng=np.random.default_rng(int(os.environ.get('SEED','7')))
    pairs=[(i,j) for i in [0,2,3,4,5] for j in [0,2,3,4,5] if i!=j]
    found=[]; found_sols=[]
    trials=int(os.environ.get('TRIALS','30'))
    wordlen=int(os.environ.get('WORDLEN','6'))
    for trial in range(trials):
        word=[pairs[rng.integers(len(pairs))] for _ in range(wordlen)]
        dirs=[1 if rng.random()<0.5 else -1 for _ in range(wordlen)]
        Ucur=U.copy(); okall=np.ones(len(U),bool)
        t0=time.time()
        for (i,j),d in zip(word,dirs):
            path=twist_path(i,j,r=0.3,ang=rng.random()*2*np.pi,dirsign=d)
            Ucur,ok=apply_path_retry(S,Ucur,path)
            okall&=ok
        new=[]
        mind=[]
        for u,o in zip(Ucur,okall):
            if not o: continue
            th=theta_of(S,u)
            if th is None: continue
            dist=min(abs(th[1]-v) for v in ex+found)
            mind.append(dist)
            if dist>2e-7 and all(abs(th[1]-v)>2e-7 for v in new):
                new.append(th[1]); found_sols.append(u)
        mind=np.array(mind) if mind else np.array([9])
        print(f'trial {trial} word {word} dirs {dirs} ok {okall.sum()}/{len(U)} new {len(new)} '
              f'mindist max {mind.max():.2e} t={time.time()-t0:.1f}s',flush=True)
        for v in new: print('  NEW a1',v,flush=True)
        found+=new
        if found_sols:
            np.save('twist_word_new_sols.npy',np.array(found_sols))
            np.save('twist_word_L.npy',L)
            np.save('twist_word_new_a1.npy',np.array(found))
        print(' total found',len(found),flush=True)
        if len(found)>=24: break
    print('done found',len(found))
