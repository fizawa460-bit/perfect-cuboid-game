#!/usr/bin/env python3
"""BFS twist orbit of regroup-found cover, in a reparametrised system
(source Mobius transform to spread critical points, new normalisation)."""
import numpy as np
from mono_own import System, theta_of, mobius_poly, homB, track_par
from twist_hunt import load_system, twist_path, W_of, Bvals

def reparametrise(S,u,rng):
    p,q,c=S.unpack(u[None]); p,q,c=p[0],q[0],c[0]
    best=None
    for trial in range(200):
        T=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
        if abs(np.linalg.det(T))<0.3: continue
        Ti=np.linalg.inv(T)
        cnew=(Ti[0,0]*c+Ti[0,1])/(Ti[1,0]*c+Ti[1,1])
        if not np.isfinite(cnew).all(): continue
        sep=min(abs(cnew[i]-cnew[j]) for i in range(12) for j in range(i))
        score=sep/(1+np.abs(cnew).max())
        if best is None or score>best[0]:
            best=(score,T,cnew)
    score,T,cnew=best
    print('reparam score',score,'crit max',np.abs(cnew).max())
    P2,Q2=mobius_poly(p,T),mobius_poly(q,T)
    L=rng.normal(size=16)+1j*rng.normal(size=16)
    x=np.concatenate([P2,Q2]); x=x/(x@L)
    S2=System(S.ys,cnew[:3],L)
    uu=np.concatenate([x,cnew[3:]])
    Wfull=homB()[S2.ys]
    for _ in range(10):
        F,J,_=S2.FJ(uu[None],Wfull[None])
        uu=uu-np.linalg.solve(J[0],F[0])
    F,J,_=S2.FJ(uu[None],Wfull[None])
    print('residual',np.linalg.norm(F),'jac cond',np.linalg.cond(J[0]))
    print('theta',theta_of(S2,uu))
    return S2,uu,L

def apply_path2(S,U,path):
    okall=np.ones(len(U),bool); Wprev=W_of(Bvals)
    for vals in path:
        Wnext=W_of(vals)
        U0=U.copy()
        U,ok,st=track_par(S,U,Wprev,Wnext,h0=0.02)
        if (~ok).any():
            Uf,okf,st=track_par(S,U0[~ok],Wprev,Wnext,h0=0.002,hmin=1e-10,dmax=1e-2)
            U[~ok]=Uf; idx=np.nonzero(~ok)[0]; ok[idx[okf]]=True
        okall&=ok; Wprev=Wnext
    return U,okall

if __name__=='__main__':
    S,U,L=load_system('mono_sols_111333_polished.npy')
    legs=np.load('mono_legs_111333_polished.npy')
    ex=[]
    for v in legs[:,1]:
        if all(abs(v-k)>1e-6 for k in ex): ex.append(v)
    sols0=np.load('orbit24_sols.npy')
    rng=np.random.default_rng(3)
    S2,u0,L2=reparametrise(S,sols0[0],rng)
    sols=[u0]; thetas=[theta_of(S2,u0)[1]]
    pairs=[(i,j) for i in [0,2,3,4,5] for j in [0,2,3,4,5] if i!=j]
    for round_ in range(15):
        Ucur=np.array(sols); added=0
        for (i,j) in pairs:
            Uend,ok=apply_path2(S2,Ucur.copy(),twist_path(i,j,ang=0.7))
            print(' round',round_,'twist',i,j,'ok',ok.sum(),'/',len(Ucur),flush=True)
            for u,o in zip(Uend,ok):
                if not o: continue
                th=theta_of(S2,u)
                if th is None: continue
                if all(abs(th[1]-v)>1e-7 for v in thetas):
                    thetas.append(th[1]); sols.append(u); added+=1
                    print('  new a1',th[1],'total',len(sols),
                          'known?',min(abs(th[1]-v) for v in ex)<1e-6,flush=True)
        print('round',round_,'added',added,'total',len(sols),flush=True)
        np.save('orbit24_bfs_sols.npy',np.array(sols))
        np.save('orbit24_bfs_a1.npy',np.array(thetas))
        np.save('orbit24_bfs_L.npy',L2)
        np.save('orbit24_bfs_fixed.npy',S2.fixed)
        if added==0 or len(sols)>=40: break
    print('orbit size',len(sols))
    print('overlap known',sum(1 for v in thetas if min(abs(v-e) for e in ex)<1e-6))
