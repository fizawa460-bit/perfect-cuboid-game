import numpy as np, json
from twist_hunt import load_system, twist_path, apply_path
from mono_own import theta_of
from numeric_covers import canonical_theta
S,U,Lsys=load_system('mono_sols_111333_polished.npy')
legs=np.load('mono_legs_111333_polished.npy')
data=json.load(open('identify111333_classes.json')); kept=data['kept']
known_legs=legs[kept]
pre=[1,24,137,195,227,260,316,393,440,448,507,556,581,612,621,624,638,646]
sel=[kept[n] for n in pre]
path=twist_path(0,3,r=0.3,ang=2.1,dirsign=-1)
Uend,ok=apply_path(S,U[sel].copy(),path)
print('ok',ok.sum())
for idx,u in zip(np.array(sel)[ok],Uend[ok]):
    p,q,cc=S.unpack(u[None]); cc=cc[0]
    sep=min(abs(cc[i]-cc[j]) for i in range(12) for j in range(i))
    th_raw=canonical_theta(p[0],q[0])
    th=theta_of(S,u)
    if th_raw is not None:
        d=np.linalg.norm(known_legs-np.array(th_raw),axis=1)
        print(f'sol {idx}: critsep {sep:.3e} theta_of {"None" if th is None else "ok"} raw legs min dist {d.min():.3e} a0 {th_raw[2]:.3e} b0 {th_raw[5]:.3e} a1 {th_raw[1]}')
    else:
        print(f'sol {idx}: critsep {sep:.3e} canonical_theta None')
