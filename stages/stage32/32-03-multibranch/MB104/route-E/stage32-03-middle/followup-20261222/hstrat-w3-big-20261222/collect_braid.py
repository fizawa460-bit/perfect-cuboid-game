#!/usr/bin/env python3
import numpy as np, itertools, time, os, sys
from mono_own import System, track_par, homB, theta_of
from identify111333 import Tracker, loop_path, match_perm, Z0
TYPE=sys.argv[1]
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
BVAL=[0j,None,1+0j,-1+0j,1j,-1j]
def main():
    ys=[y for y in range(6) for _ in range(prof[y])]
    fixed=np.array([0.31+0.17j,-0.52+0.44j,0.13-0.61j])
    Uall=np.load(f'mono_sols_{TYPE}.npy')
    order=np.load(f'covers{TYPE}_order.npy'); Uknown=np.load(f'covers{TYPE}_sols.npy')
    A=Uall[:200,:16]; L,_,_,_=np.linalg.lstsq(A,np.ones(len(A)),rcond=None)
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
    _lg=np.load(f'covers{TYPE}_legs.npy',allow_pickle=True)
    legs_dict={int(c):np.array(_lg[i],dtype=complex) for i,c in enumerate(order)}
    legs_known=np.array([legs_dict[c] for c in sorted(sols)],dtype=complex)
    print('known',len(sols),flush=True)
    rng=np.random.default_rng(int(os.environ.get('SEED','5')))
    pairs=[(i,j) for i in [0,2,3,4,5] for j in [0,2,3,4,5] if i!=j]
    pairs=pairs*15; rng.shuffle(pairs)
    for trial,(i,j) in enumerate(pairs):
        if len(sols)>=3080: break
        # lasso: Bi moves to near Bj, circles Bj once CCW, returns
        Bi,Bj=BVAL[i],BVAL[j]
        r=float(rng.uniform(0.15,0.3))
        start=Bj+r*(Bi-Bj)/abs(Bi-Bj)
        pts=[Bi,start]
        ang0=np.angle(start-Bj); direc=1 if rng.random()<0.5 else -1
        for k in range(1,17):
            pts.append(Bj+r*np.exp(1j*(ang0+direc*2*np.pi*k/16)))
        pts.append(Bi)
        # check min distance to other branch values
        others=[BVAL[k] for k in [0,2,3,4,5] if k not in (i,j)]
        mind=min(abs(p-o) for p in pts for o in others)
        keys=sorted(sols); sub=rng.choice(len(keys),size=min(1500,len(keys)),replace=False)
        Ucur=np.array([sols[keys[t]] for t in sub]); U0=Ucur.copy(); okall=np.ones(len(Ucur),bool); t0=time.time()
        for pa,pb in zip(pts[:-1],pts[1:]):
            Wa=B0.copy(); Wb=B0.copy(); Wa[i]=[pa,1]; Wb[i]=[pb,1]
            Ucur,ok,st=track_par(S,Ucur,Wa[ys],Wb[ys],h0=0.1)
            okall&=ok
        cand=polish(Ucur[okall])
        keep=[]; cand_legs=[]
        for t,u in enumerate(cand):
            th=theta_of(S,u)
            if th is None: continue
            if np.linalg.norm(legs_known-th,axis=1).min()>1e-8:
                keep.append(t);cand_legs.append(th)
        cand=cand[keep] if keep else cand[:0]
        cls=identify(cand); new=0
        for t,c in enumerate(cls):
            if c>=0 and c not in sols:
                sols[c]=cand[t];new+=1;legs_dict[c]=cand_legs[t];legs_known=np.vstack([legs_known,cand_legs[t]])
        print(f'trial {trial} pair {i}->{j} mind {mind:.2f} ok {okall.sum()}/{len(U0)} cand {len(cand)} bad {sum(1 for c in cls if c<0)} new {new} total {len(sols)} t={time.time()-t0:.1f}s',flush=True)
        order=sorted(sols)
        np.save(f'covers{TYPE}_sols.npy',np.array([sols[c] for c in order]))
        np.save(f'covers{TYPE}_order.npy',np.array(order))
        np.save(f'covers{TYPE}_legs.npy',np.array([legs_dict[c] for c in order]))
    print('final',len(sols),'missing',sorted(set(range(3080))-set(sols)))
if __name__=='__main__': main()
