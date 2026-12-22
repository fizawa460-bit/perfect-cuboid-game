#!/usr/bin/env python3
"""2-step braid lasso fetch for remaining 121233 classes (3,308,324).
Paths of length 2 from well-conditioned known starts; intermediate
class must identify correctly before step 2. Env: TARGETS, RADII, MAXPATH
"""
import numpy as np, json, os, itertools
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
            U=U-np.linalg.solve(J,F[:,:,None])[:,:,0]
        return U
    h0=float(os.environ.get('H0STEP','0.1'))
    def apply_lasso(U,gi,r):
        i,j=gens[gi]
        if i<j: movePos,aroundPos,direc=i,j,1
        else: movePos,aroundPos,direc=j,i,-1
        moveB,aroundB=O[movePos],O[aroundPos]
        if BVAL[aroundB] is None: direc=-direc
        pts=lasso_pts(moveB,aroundB,direc,r); okall=np.ones(len(U),bool)
        for pa,pb in zip(pts[:-1],pts[1:]):
            Wa=B0.copy(); Wb=B0.copy(); Wa[moveB]=hom(pa); Wb[moveB]=hom(pb)
            ph=np.vdot(Wa[moveB],Wb[moveB])
            if abs(ph)>0: Wb[moveB]*=np.conj(ph)/abs(ph)
            U,ok,st=track_par(S,U,Wa[ys],Wb[ys],h0=h0,hmin=1e-11,
                              dmax=float(os.environ.get('DMAX','0.03')))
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
    targets=[int(x) for x in os.environ.get('TARGETS','3,308,324').split(',')]
    radii=[float(x) for x in os.environ.get('RADII','0.22,0.12,0.35,0.06').split(',')]
    maxpath=int(os.environ.get('MAXPATH','300'))
    for m in targets:
        if m in sols:
            print(m,'already known',flush=True); continue
        paths=[]
        for g1 in range(len(gens)):
            for g2 in range(len(gens)):
                # start s: act[g2, act[g1,s]] == m
                mid=np.nonzero(act[g2]==m)[0]
                for mm in mid:
                    for s in np.nonzero(act[g1]==mm)[0]:
                        s=int(s)
                        if s in sols:
                            lg=legs_dict[s]
                            paths.append((float(min(abs(lg[2]),abs(lg[5]))),s,g1,int(mm),g2))
        paths.sort(key=lambda p:(abs(gens[p[2]][0]-gens[p[2]][1])==1 and abs(gens[p[4]][0]-gens[p[4]][1])==1, p[0]),reverse=True)
        print('target',m,'2step paths',len(paths),'best cond',
              [round(p[0],8) for p in paths[:5]],flush=True)
        got=False; attempt=0; cache1={}
        for r in radii:
            if got: break
            for cd,start,g1,mid,g2 in paths:
                if attempt>=maxpath: break
                attempt+=1
                try:
                    key=(start,g1,r)
                    if key in cache1:
                        U,cls1=cache1[key][0].copy(),cache1[key][1]
                    else:
                        U,ok=apply_lasso(sols[start][None].copy(),g1,r)
                        th=theta_of(S,U[0])
                        if th is not None and mid in sols and \
                           np.linalg.norm(legs_dict[mid]-th)<1e-8:
                            cls1=[mid]
                        else:
                            cls1=identify(U)
                        cache1[key]=(U.copy(),cls1)
                    known_legs=np.array([legs_dict[c] for c in sorted(sols)])
                    if cls1!=[mid]:
                        print(f' att{attempt} r={r} {start}-{gens[g1]}->{cls1} expect{mid}',flush=True)
                        continue
                    U2,ok2=apply_lasso(U.copy(),g2,r)
                    th2=theta_of(S,U2[0])
                    if th2 is not None and np.linalg.norm(known_legs-th2,axis=1).min()<1e-8:
                        cls2=['known-legs']
                    else:
                        cls2=identify(U2)
                except Exception as e:
                    print(f' att{attempt} EXC {e}',flush=True); continue
                print(f' att{attempt} r={r} {start}-{gens[g1]}->{mid}-{gens[g2]}->{cls2}',flush=True)
                if cls2==[m]:
                    sols[m]=U2[0]; legs_dict[m]=theta_of(S,U2[0]); got=True
                    print(' FETCHED',m,'legs',legs_dict[m],flush=True)
                    fetched=sorted(set(sols)-set(int(c) for c in order))
                    np.savez('fetched121233.npz',classes=np.array(fetched),
                             sols=np.array([sols[c] for c in fetched]),
                             legs=np.array([legs_dict[c] for c in fetched]))
                    break
        print('fetched' if m in sols else 'FAILED',m,flush=True)
    print('known',len(sols))
if __name__=='__main__': main()
