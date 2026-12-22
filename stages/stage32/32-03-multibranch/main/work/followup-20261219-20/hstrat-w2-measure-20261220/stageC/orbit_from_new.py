#!/usr/bin/env python3
"""Re-express regroup-found cover in standard assignment, BFS its twist orbit."""
import numpy as np
from twist_hunt import load_system, twist_path, apply_path, Bvals
from mono_own import theta_of, to_system

S,U,L=load_system('mono_sols_111333_polished.npy')
legs=np.load('mono_legs_111333_polished.npy')
ex=[]
for v in legs[:,1]:
    if all(abs(v-k)>1e-6 for k in ex): ex.append(v)
new=np.load('regroup_new_sols.npy')
sols=[]; thetas=[]
for u in new:
    p,q,c=S.unpack(u[None]); p,q,c=p[0],q[0],c[0]
    vals=np.polyval(p[::-1],c)/np.polyval(q[::-1],c)
    assign=[]
    for v in vals:
        d=[abs(v-b) if np.isfinite(b) else 1/max(abs(v),1e-30) for b in Bvals]
        assign.append(int(np.argmin(d)))
    print('assign',assign,'counts',[assign.count(y) for y in range(6)])
    uu=to_system(u,np.array(assign),c,S)
    print('converted',uu is not None)
    if uu is not None:
        th=theta_of(S,uu); print('theta',th)
        sols.append(uu); thetas.append(th[1])
print('start sols',len(sols))
pairs=[(i,j) for i in [0,2,3,4,5] for j in [0,2,3,4,5] if i!=j]
for round_ in range(12):
    Ucur=np.array(sols); added=0
    for (i,j) in pairs:
        Uend,ok=apply_path(S,Ucur.copy(),twist_path(i,j,ang=0.7))
        for u,o in zip(Uend,ok):
            if not o: continue
            th=theta_of(S,u)
            if th is None: continue
            if all(abs(th[1]-v)>1e-7 for v in thetas):
                thetas.append(th[1]); sols.append(u); added+=1
                print(' round',round_,'twist',i,j,'new a1',th[1],'total',len(sols),
                      'in known?',min(abs(th[1]-v) for v in ex)<1e-6,flush=True)
    print('round',round_,'added',added,'total',len(sols),flush=True)
    np.save('orbit24_sols.npy',np.array(sols))
    np.save('orbit24_a1.npy',np.array(thetas))
    np.save('orbit24_L.npy',L)
    if added==0: break
print('orbit size',len(sols))
print('overlap known',sum(1 for v in thetas if min(abs(v-e) for e in ex)<1e-6))
