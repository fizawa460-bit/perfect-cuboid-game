import numpy as np
from mono_own import homB, theta_of
from twist_hunt import load_system
from regroup_hunt2 import track_retry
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
        Wnear=Wtarget+0.03*(rng.normal(size=Wfull.shape)+1j*rng.normal(size=Wfull.shape))
        Wnear/=np.linalg.norm(Wnear,axis=1,keepdims=True)
        okall=np.ones(len(Ucur),bool)
        for name,Wa,Wb in [('pert',Wfull,Wpert),('mid',Wpert,Wmid),('near',Wmid,Wnear),('target',Wnear,Wtarget)]:
            Ucur,ok=track_retry(S,Ucur,Wa,Wb); okall&=ok
            print(trial,name,'ok',ok.sum(),'cum',okall.sum(),flush=True)
        new=0
        for u,o in zip(Ucur,okall):
            if not o: continue
            th=theta_of(S,u)
            if th and min(abs(th[1]-v) for v in ex)>2e-7: new+=1; print(' NEW',th[1])
        print(trial,'new',new,flush=True)
