import numpy as np
from mono_own import homB
from twist_hunt import load_system
from regroup_hunt2 import track_retry
S,U,L=load_system('mono_sols_111333_polished.npy')
if __name__=='__main__':
    rng=np.random.default_rng(5)
    B0=homB(); Wfull=B0[S.ys]; ys=list(S.ys)
    for trial in range(3):
        Ucur=U[:64].copy()
        Wpert=Wfull+0.03*(rng.normal(size=Wfull.shape)+1j*rng.normal(size=Wfull.shape))
        Wpert/=np.linalg.norm(Wpert,axis=1,keepdims=True)
        assign=np.array(ys)[rng.permutation(12)]; Wtarget=B0[assign]
        z=0.7*(rng.normal(size=12)+1j*rng.normal(size=12))
        Wmid=np.stack([z,np.ones(12,complex)],-1); Wmid/=np.linalg.norm(Wmid,axis=1,keepdims=True)
        for name,Wa,Wb in [('pert',Wfull,Wpert),('mid',Wpert,Wmid),('target',Wmid,Wtarget)]:
            Ucur,ok=track_retry(S,Ucur,Wa,Wb)
            print(trial,name,'ok',ok.sum(),flush=True)
