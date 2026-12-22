#!/usr/bin/env python3
"""Batch lasso fetch for missing 121233 classes.
Groups candidates by braid generator, tracks batch, filters by legs
distance from known before identify (identify is the expensive part).
Env: RADII, H0STEP, TARGETS, PAR (track_par workers)
"""
import numpy as np, json, os
os.environ.setdefault('PAR', '4')
exec(open('fetch121233.py').read().split("def main():")[0])

def main():
    ys=[y for y in range(6) for _ in range(prof[y])]
    fixed=np.array([0.31+0.17j,-0.52+0.44j,0.13-0.61j])
    order=np.load(f'covers{TYPE}_order.npy'); Uknown=np.load(f'covers{TYPE}_sols.npy')
    legs=np.load(f'covers{TYPE}_legs.npy').astype(complex)
    L,_,_,_=np.linalg.lstsq(Uknown[:500,:16],np.ones(500),rcond=None)
    S=System(ys,fixed,L); B0=homB(); Wfull=B0[ys]
    def polish(U):
        for it in range(8):
            F,J,_=S.FJ(U,np.broadcast_to(Wfull,(len(U),12,2)))
            dx=np.linalg.solve(J,F[:,:,None])[:,:,0]; U=U-dx
        return U
    h0=float(os.environ.get('H0STEP','0.005'))
    def apply_lasso(U,moveB,aroundB,direc,r):
        pts=lasso_pts(moveB,aroundB,direc,r); okall=np.ones(len(U),bool)
        for pa,pb in zip(pts[:-1],pts[1:]):
            Wa=B0.copy(); Wb=B0.copy(); Wa[moveB]=hom(pa); Wb[moveB]=hom(pb)
            ph=np.vdot(Wa[moveB],Wb[moveB])
            if abs(ph)>0: Wb[moveB]*=np.conj(ph)/abs(ph)
            U,ok,st=track_par(S,U,Wa[ys],Wb[ys],h0=h0,hmin=1e-11,dmax=1e-3)
            okall&=ok
        return polish(U),okall
    act=np.load(f'braid_act_{TYPE}.npy')
    gens=[tuple(g) for g in json.load(open(f'braid_gens_{TYPE}.json'))]
    sols={int(c):Uknown[i] for i,c in enumerate(order)}
    legs_dict={int(c):legs[i] for i,c in enumerate(order)}
    if os.path.exists('fetched121233.npz'):
        z=np.load('fetched121233.npz')
        for c,u,lg in zip(z['classes'],z['sols'],z['legs']):
            sols[int(c)]=u; legs_dict[int(c)]=lg
    missing=sorted(set(range(len(reps)))-set(sols))
    if os.environ.get('TARGETS'):
        missing=[int(x) for x in os.environ['TARGETS'].split(',') if int(x) in missing]
    print('known',len(sols),'missing',missing,flush=True)
    radii=[float(x) for x in os.environ.get('RADII','0.22,0.12,0.35,0.06,0.5,0.03').split(',')]
    for m in missing:
        if m in sols: continue
        bygen={}
        for gi,g in enumerate(gens):
            starts=[int(s) for s in np.nonzero(act[gi]==m)[0] if int(s) in sols]
            if starts: bygen[gi]=starts
        got=False
        for r in radii:
            if got: break
            for gi,starts in bygen.items():
                if got: break
                i,j=gens[gi]
                if i<j: movePos,aroundPos,direc=i,j,1
                else: movePos,aroundPos,direc=j,i,-1
                U0=np.array([sols[s] for s in starts])
                try:
                    U,ok=apply_lasso(U0.copy(),O[movePos],O[aroundPos],
                                      -direc if BVAL[O[aroundPos]] is None else direc,r)
                except Exception as e:
                    print(m,'r',r,'gen',gens[gi],'EXC',e,flush=True); continue
                known_legs=np.array([legs_dict[c] for c in sorted(sols)])
                cand=[]
                for k in range(len(starts)):
                    if not ok[k]: continue
                    th=theta_of(S,U[k])
                    if th is None: continue
                    if np.linalg.norm(known_legs-th,axis=1).min()>1e-7:
                        cand.append((k,th))
                print(m,'r',r,'gen',gens[gi],'starts',len(starts),'ok',int(ok.sum()),
                      'newlegs',len(cand),flush=True)
                if cand:
                    cls=identify(np.array([U[k] for k,_ in cand]))
                    print('  identify',cls,flush=True)
                    for (k,th),c in zip(cand,cls):
                        if c>=0 and c not in sols:
                            sols[c]=U[k]; legs_dict[c]=th
                            print('  FETCHED',c,'legs',th,flush=True)
                            if c==m: got=True
                    fetched=sorted(set(sols)-set(int(c) for c in order))
                    np.savez('fetched121233.npz',classes=np.array(fetched),
                             sols=np.array([sols[c] for c in fetched]),
                             legs=np.array([legs_dict[c] for c in fetched]))
        print('fetched' if m in sols else 'FAILED',m,flush=True)
    print('final known',len(sols),'missing',sorted(set(range(len(reps)))-set(sols)))
if __name__=='__main__': main()
