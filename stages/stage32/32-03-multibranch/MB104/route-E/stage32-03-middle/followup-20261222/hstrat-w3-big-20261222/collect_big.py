#!/usr/bin/env python3
import numpy as np, itertools, json, time, os, sys
from collections import Counter
from mono_own import System, track_par, homB, theta_of
from identify111333 import Tracker, loop_path, match_perm, Z0
TYPE=sys.argv[1]; TARGET=int(sys.argv[2]) if len(sys.argv)>2 else 3080
O=[3,0,5,2,1,4]; prof=[int(c) for c in TYPE]; ang=[prof[O[k]] for k in range(6)]
def comp(a,b): return tuple(a[b[i]] for i in range(7))
def inv(a):
    r=[0]*7
    for i,v in enumerate(a): r[v]=i
    return tuple(r)
def cyc(a):
    seen=[0]*7;lens=[]
    for i in range(7):
        if not seen[i]:
            j=i;l=0
            while not seen[j]: seen[j]=1;j=a[j];l+=1
            lens.append(l)
    return tuple(sorted(lens,reverse=True))
H0=(1,0,3,2,4,5,6)
CENT=[s for s in itertools.permutations(range(7)) if comp(comp(s,H0),inv(s))==H0]
def canonical(h):
    pairs=[];fixed=[];seen=[0]*7
    for i in range(7):
        if seen[i]: continue
        if h[0][i]==i: fixed.append(i);seen[i]=1
        else: pairs.append((i,h[0][i]));seen[i]=seen[h[0][i]]=1
    if len(pairs)!=2 or len(fixed)!=3: return None
    s=[0]*7; s[pairs[0][0]]=0;s[pairs[0][1]]=1;s[pairs[1][0]]=2;s[pairs[1][1]]=3
    for i,v in enumerate(fixed): s[v]=4+i
    s=tuple(s);si=inv(s); h=tuple(comp(comp(s,gg),si) for gg in h)
    return min(tuple(comp(comp(t,gg),inv(t)) for gg in h) for t in CENT)
reps=[tuple(tuple(int(ch) for ch in p) for p in line.split()) for line in open(f'nielsen_{TYPE}_reps.txt')]
index={g:i for i,g in enumerate(reps)}
CT={0:(1,)*7,1:(2,1,1,1,1,1),2:(2,2,1,1,1),3:(2,2,2,1)}
EXPECTED=[CT[d] for d in ang]
def main():
    ys=[y for y in range(6) for _ in range(prof[y])]
    fixed=np.array([0.31+0.17j,-0.52+0.44j,0.13-0.61j])
    Uall=np.load(f'mono_sols_{TYPE}.npy')
    order=np.load(f'covers{TYPE}_order.npy'); Uknown=np.load(f'covers{TYPE}_sols.npy')
    A=Uall[:200,:16]; L,_,_,_=np.linalg.lstsq(A,np.ones(len(A)),rcond=None)
    print('L residual',np.abs(Uall[:,:16]@L-1).max(),flush=True)
    S=System(ys,fixed,L); B0=homB(); Wfull=B0[ys]
    def polish(U):
        for it in range(6):
            F,J,_=S.FJ(U,np.broadcast_to(Wfull,(len(U),12,2)))
            dx=np.linalg.solve(J,F[:,:,None])[:,:,0]; U=U-dx
        return U
    def identify(Usub):
        if len(Usub)==0: return []
        tr=Tracker(Usub); x0=tr.roots_at(Z0); allperms=[]
        for i in range(6):
            x1=tr.track(x0,loop_path(i)); perms,maxd=match_perm(x0,x1); allperms.append(perms)
        out=[]
        for n in range(len(Usub)):
            g=[allperms[i][n] for i in range(6)]; h=tuple(g[O[k]] for k in range(6))
            if [cyc(x) for x in h]!=EXPECTED: out.append(-1);continue
            out.append(index.get(canonical(h),-2))
        return out
    sols={int(c):Uknown[i] for i,c in enumerate(order)}
    legs_known=np.array([theta_of(S,sols[c]) if theta_of(S,sols[c]) is not None else [1e9]*6 for c in sorted(sols)],dtype=complex)
    print('known',len(sols),'missing',TARGET-len(sols),flush=True)
    rng=np.random.default_rng(int(os.environ.get('SEED','7')))
    for loop in range(int(os.environ.get('LOOPS','40'))):
        if len(sols)>=TARGET: break
        def rnd():
            Wr=B0.copy(); fin=[0,2,3,4,5]
            Wr[fin,0]=B0[fin,0]+float(os.environ.get('SCALE','2.0'))*(rng.normal(size=5)+1j*rng.normal(size=5)); return Wr
        B1,B2=rnd(),rnd(); Ucur=np.array([sols[c] for c in sorted(sols)]); U0=Ucur.copy()
        okall=np.ones(len(Ucur),bool); t0=time.time()
        for Wa,Wb in [(Wfull,B1[ys]),(B1[ys],B2[ys]),(B2[ys],Wfull)]:
            Ucur,ok,st=track_par(S,Ucur,Wa,Wb); okall&=ok
        if (~okall).any():
            Uf=U0[~okall]; okf=np.ones(len(Uf),bool)
            for Wa,Wb in [(Wfull,B1[ys]),(B1[ys],B2[ys]),(B2[ys],Wfull)]:
                Uf,ok,st=track_par(S,Uf,Wa,Wb,h0=0.005,hmin=1e-9,dmax=1e-2); okf&=ok
            Ucur[~okall]=Uf; idx=np.nonzero(~okall)[0]; okall[idx[okf]]=True
        cand=polish(Ucur[okall])
        # filter by legs distance from known
        cand_legs=[]; keep=[]
        for i,u in enumerate(cand):
            th=theta_of(S,u)
            if th is None: continue
            if os.environ.get('IDENTIFY_ALL') or np.linalg.norm(legs_known-th,axis=1).min()>float(os.environ.get('LEGSTOL','1e-7')):
                keep.append(i); cand_legs.append(th)
        cand=cand[keep] if keep else cand[:0]
        cls=identify(cand); print(' identify bad',sum(1 for c in cls if c<0),'distinct',len(set(c for c in cls if c>=0)),'missing-hit',sorted(set(cls)&set(range(TARGET))-set(sols)),flush=True); new=0
        for i,c in enumerate(cls):
            if c>=0 and c not in sols:
                sols[c]=cand[i]; new+=1
                legs_known=np.vstack([legs_known,cand_legs[i]])
        print(f'loop {loop}: ok {okall.sum()}/{len(U0)} cand-new-legs {len(cand)} new classes {new} total {len(sols)}/{TARGET} t={time.time()-t0:.1f}s',flush=True)
        order=sorted(sols)
        np.save(f'covers{TYPE}_sols.npy',np.array([sols[c] for c in order]))
        np.save(f'covers{TYPE}_order.npy',np.array(order))
        legs=np.array([theta_of(S,sols[c]) for c in order],dtype=object)
        np.save(f'covers{TYPE}_legs.npy',np.array([l if l is not None else [np.nan]*6 for l in legs]))
    print('final',len(sols),'missing',sorted(set(range(TARGET))-set(sols)))
if __name__=='__main__': main()
