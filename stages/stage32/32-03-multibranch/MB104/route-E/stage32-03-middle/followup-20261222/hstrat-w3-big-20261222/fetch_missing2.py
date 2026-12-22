#!/usr/bin/env python3
import numpy as np, itertools, sys, json, os
exec(open('fetch_missing.py').read().split("def main():")[0])
def main2():
    ys=[y for y in range(6) for _ in range(prof[y])]
    fixed=np.array([0.31+0.17j,-0.52+0.44j,0.13-0.61j])
    Uall=np.load(f'mono_sols_{TYPE}.npy'); order=np.load(f'covers{TYPE}_order.npy'); Uknown=np.load(f'covers{TYPE}_sols.npy')
    A=Uall[:200,:16]; L,_,_,_=np.linalg.lstsq(A,np.ones(len(A)),rcond=None)
    S=System(ys,fixed,L); B0=homB(); Wfull=B0[ys]
    def polish(U):
        for it in range(8):
            F,J,_=S.FJ(U,np.broadcast_to(Wfull,(len(U),12,2)))
            dx=np.linalg.solve(J,F[:,:,None])[:,:,0]; U=U-dx
        return U
    def apply_lasso(U,moveB,aroundB,direc):
        pts=lasso_pts(moveB,aroundB,direc); okall=np.ones(len(U),bool)
        for pa,pb in zip(pts[:-1],pts[1:]):
            Wa=B0.copy();Wb=B0.copy();Wa[moveB]=hom(pa);Wb[moveB]=hom(pb)
            ph=np.vdot(Wa[moveB],Wb[moveB])
            if abs(ph)>0: Wb[moveB]*=np.conj(ph)/abs(ph)
            U,ok,st=track_par(S,U,Wa[ys],Wb[ys],h0=0.02,hmin=1e-10,dmax=1e-2); okall&=ok
        return polish(U),okall
    act=np.load(f'braid_act_{TYPE}.npy'); gens=[tuple(g) for g in json.load(open(f'braid_gens_{TYPE}.json'))]
    invact=np.empty_like(act)
    for gi in range(len(gens)): invact[gi,act[gi]]=np.arange(act.shape[1])
    sols={int(c):Uknown[i] for i,c in enumerate(order)}
    legs_dict={}
    _lg=np.load(f'covers{TYPE}_legs.npy',allow_pickle=True)
    if len(_lg)==len(order): legs_dict={int(c):np.array(_lg[i],dtype=complex) for i,c in enumerate(order)}
    def cond(c):
        lg=legs_dict.get(c)
        if lg is None: return 0
        return min(abs(lg[2]),abs(lg[5]))
    missing=sorted(set(range(len(reps)))-set(sols))
    print('known',len(sols),'missing',missing,flush=True)
    for m in missing:
        cands=[]
        for length in [2,3]:
            for seq in itertools.product(range(len(gens)),repeat=length):
                c=m
                for gi in reversed(seq): c=int(invact[gi,c])
                if c in sols:
                    cands.append((cond(c),c,seq))
            if cands: break
        cands.sort(reverse=True)
        print('target',m,'path cands',len(cands),'best cond',[round(float(x[0]),6) for x in cands[:5]],flush=True)
        got=False
        for attempt,(cd,start,seq) in enumerate(cands[:40]):
            U=sols[start][None].copy(); cur=start; good=True
            for gi in seq:
                i,j=gens[gi]
                if i<j: movePos,aroundPos,direc=i,j,1
                else: movePos,aroundPos,direc=j,i,-1
                U,ok=apply_lasso(U,O[movePos],O[aroundPos],-direc if BVAL[O[aroundPos]] is None else direc)
                expect=int(act[gi,cur]); cls=identify(U)
                if cls!=[expect]:
                    good=False; break
                cur=expect
            print(f' attempt {attempt} start {start} cond {cd:.2e} seq {[gens[g] for g in seq]} -> {cur if good else cls} expect {m}',flush=True)
            if good and cur==m:
                sols[m]=U[0]; legs_dict[m]=theta_of(S,U[0]); got=True; break
        print(' fetched' if got else ' FAILED',m,flush=True)
        order2=sorted(sols)
        np.save(f'covers{TYPE}_sols.npy',np.array([sols[c] for c in order2]))
        np.save(f'covers{TYPE}_order.npy',np.array(order2))
        if len(legs_dict)==len(sols): np.save(f'covers{TYPE}_legs.npy',np.array([legs_dict[c] for c in order2]))
    print('final',len(sols),'missing',sorted(set(range(len(reps)))-set(sols)))
main2()
