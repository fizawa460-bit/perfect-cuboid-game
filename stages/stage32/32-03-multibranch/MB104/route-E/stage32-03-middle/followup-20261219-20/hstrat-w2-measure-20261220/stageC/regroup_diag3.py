import numpy as np
from mono_own import homB, theta_of
from twist_hunt import load_system
from regroup_hunt2 import track_retry

def polish(S,U,W,iters=30):
    U=U.copy(); ok=np.zeros(len(U),bool)
    for i in range(len(U)):
        u=U[i]
        for it in range(iters):
            F,J,_=S.FJ(u[None],W[None])
            try: dx=np.linalg.solve(J[0],F[0])
            except np.linalg.LinAlgError: break
            # damping
            step=1.0
            n0=np.linalg.norm(F[0])
            for _ in range(10):
                un=u-step*dx
                Fn,_,_=S.FJ(un[None],W[None])
                if np.isfinite(Fn).all() and np.linalg.norm(Fn[0])<n0: break
                step*=0.5
            u=u-step*dx
            if np.linalg.norm(step*dx)<1e-13*(1+np.abs(u).max()): break
        F,_,_=S.FJ(u[None],W[None])
        U[i]=u
        ok[i]=np.linalg.norm(F[0])<1e-9*(1+np.abs(u).max())
    return U,ok

if __name__=='__main__':
    S,U,L=load_system('mono_sols_111333_polished.npy')
    legs=np.load('mono_legs_111333_polished.npy')
    ex=[]
    for v in legs[:,1]:
        if all(abs(v-k)>1e-6 for k in ex): ex.append(v)
    rng=np.random.default_rng(5)
    B0=homB(); Wfull=B0[S.ys]; ys=list(S.ys)
    for trial in range(6):
        Ucur=U[:64].copy()
        Wpert=Wfull+0.03*(rng.normal(size=Wfull.shape)+1j*rng.normal(size=Wfull.shape))
        Wpert/=np.linalg.norm(Wpert,axis=1,keepdims=True)
        assign=np.array(ys)[rng.permutation(12)]
        Wtarget=B0[assign].astype(complex)
        Wtarget/=np.linalg.norm(Wtarget,axis=1,keepdims=True)
        z=0.7*(rng.normal(size=12)+1j*rng.normal(size=12))
        Wmid=np.stack([z,np.ones(12,complex)],-1); Wmid/=np.linalg.norm(Wmid,axis=1,keepdims=True)
        for eps in [0.03,0.01,0.003]:
            Wnear=Wtarget+eps*(rng.normal(size=Wfull.shape)+1j*rng.normal(size=Wfull.shape))
            Wnear/=np.linalg.norm(Wnear,axis=1,keepdims=True)
            U2,ok1=track_retry(S,Ucur.copy(),Wfull,Wpert)
            U2,ok2=track_retry(S,U2,Wpert,Wmid)
            U2,ok3=track_retry(S,U2,Wmid,Wnear)
            U2,okp=polish(S,U2,Wtarget)
            okall=ok1&ok2&ok3&okp
            new=[]
            for u,o in zip(U2,okall):
                if not o: continue
                th=theta_of(S,u)
                if th and min(abs(th[1]-v) for v in ex)>2e-7 and all(abs(th[1]-v)>2e-7 for v in new):
                    new.append(th[1])
            print(trial,'eps',eps,'legs',ok1.sum(),ok2.sum(),ok3.sum(),'polish',okp.sum(),'cum',okall.sum(),'new',len(new),flush=True)
            for v in new: print('  NEW',v)
