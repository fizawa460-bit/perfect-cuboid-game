#!/usr/bin/env python3
"""Full-twist loops of one branch value around another, tracking known covers.
Previous triangle loops apparently generated only a subgroup (648/672).
Nielsen enumeration (nielsen111333.c) gives 672 canonical tuples and a
single pure-braid orbit, so full twists should reach the missing 24.
"""
import sys, os, time
import numpy as np
from mono_own import System, track, track_par, theta_of, homB

prof=[1,1,1,3,3,3]; ys=[y for y in range(6) for _ in range(prof[y])]
fixed=np.array([0.31+0.17j,-0.52+0.44j,0.13-0.61j])
Bvals=[0j,np.inf,1+0j,-1+0j,1j,-1j]

def load_system(fname):
    U=np.load(fname)
    A=U[:100,:16]
    L,_,_,_=np.linalg.lstsq(A,np.ones(len(A)),rcond=None)
    return System(ys,fixed,L),U,L

def W_of(vals):
    # vals: list of 6 branch values (finite or inf) -> W (12,2) per crit
    hom=[]
    for v in vals:
        hom.append([1+0j,0j] if np.isinf(v) else [v,1+0j])
    return np.array(hom,complex)[ys]

def twist_path(i,j,r=0.3,ang=0.7,ncirc=16,dirsign=1):
    """Branch value i loops once around j. Returns list of branch-value lists."""
    Bi,Bj=Bvals[i],Bvals[j]
    assert np.isfinite(Bi) and np.isfinite(Bj)
    P=Bj+r*np.exp(1j*ang)
    pts=[]
    # segment Bi -> P
    for t in np.linspace(0,1,5)[1:]:
        pts.append(Bi*(1-t)+P*t)
    # circle around Bj
    for k in range(1,ncirc+1):
        pts.append(Bj+r*np.exp(1j*(ang+dirsign*2*np.pi*k/ncirc)))
    # segment P -> Bi
    for t in np.linspace(0,1,5)[1:]:
        pts.append(P*(1-t)+Bi*t)
    out=[]
    for z in pts:
        vals=list(Bvals); vals[i]=z; out.append(vals)
    return out

def apply_path(S,U,path):
    okall=np.ones(len(U),bool)
    Wprev=W_of(Bvals)
    for vals in path:
        Wnext=W_of(vals)
        U,ok,st=track_par(S,U,Wprev,Wnext,h0=0.05)
        okall&=ok
        Wprev=Wnext
    return U,okall

def distinct_new(S,U,existing_a1,tol=1e-6):
    new=[]
    for u in U:
        th=theta_of(S,u)
        if th is None: continue
        if all(abs(th[1]-v)>tol for v in existing_a1) and all(abs(th[1]-v)>tol for v in new):
            new.append(th[1])
    return new

if __name__=='__main__':
    fname=sys.argv[1] if len(sys.argv)>1 else 'mono_sols_111333_polished.npy'
    S,U,L=load_system(fname)
    legs=np.load('mono_legs_111333.npy')
    existing=list(legs[:,1])
    # distinct existing
    ex=[]
    for v in existing:
        if all(abs(v-k)>1e-6 for k in ex): ex.append(v)
    print('sols',len(U),'existing distinct a1 (legs file)',len(ex),flush=True)
    subset=int(os.environ.get('SUBSET','0'))
    if subset: U=U[:subset]
    rng=np.random.default_rng(int(os.environ.get('SEED','1')))
    pairs=[(i,j) for i in [0,2,3,4,5] for j in [0,2,3,4,5] if i!=j]
    allnew=[]
    for trial,(i,j) in enumerate(pairs):
        for dirsign in [1,-1]:
            ang=rng.random()*2*np.pi
            path=twist_path(i,j,r=0.3,ang=ang,dirsign=dirsign)
            t0=time.time()
            Uend,ok=apply_path(S,U.copy(),path)
            new=distinct_new(S,Uend[ok],ex+allnew)
            print(f'twist i={i} j={j} dir={dirsign} ang={ang:.2f} ok={ok.sum()}/{len(U)} new={len(new)} t={time.time()-t0:.1f}s',flush=True)
            for v in new: print('  NEW a1',v,flush=True)
            if new:
                # save sols that gave new thetas
                keep=[]
                for u in Uend[ok]:
                    th=theta_of(S,u)
                    if th is not None and any(abs(th[1]-v)<=1e-6 for v in new):
                        keep.append(u)
                np.save(f'twist_new_sols_{i}_{j}_{dirsign}.npy',np.array(keep))
                np.save('twist_L.npy',L)
            allnew+=new
            print(' total new so far',len(allnew),flush=True)
    print('done total new',len(allnew))
