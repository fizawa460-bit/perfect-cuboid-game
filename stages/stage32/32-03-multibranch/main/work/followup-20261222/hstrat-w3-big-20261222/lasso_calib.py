#!/usr/bin/env python3
import numpy as np, itertools, sys, json
from mono_own import System, track_par, homB, theta_of
from identify111333 import Tracker, loop_path, match_perm, Z0
TYPE='112233'; O=[3,0,5,2,1,4]; prof=[int(c) for c in TYPE]; ang=[prof[O[k]] for k in range(6)]
POS2B=O; BVAL=[0j,None,1+0j,-1+0j,1j,-1j]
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
def identify(Usub):
    tr=Tracker(Usub); x0=tr.roots_at(Z0); allperms=[]
    for i in range(6):
        x1=tr.track(x0,loop_path(i)); perms,maxd=match_perm(x0,x1); allperms.append(perms)
    out=[]
    for n in range(len(Usub)):
        g=[allperms[i][n] for i in range(6)]; h=tuple(g[O[k]] for k in range(6))
        if [cyc(x) for x in h]!=EXPECTED: out.append(-1);continue
        out.append(index.get(canonical(h),-2))
    return out
def hom(z):
    if z is None: return np.array([1,0],complex)
    v=np.array([z,1],complex); return v/np.linalg.norm(v)
def lasso_pts(bi,bj,direc,r=0.22):
    # move Bi around Bj; both finite for calib
    start=bj+r*(bi-bj)/abs(bi-bj); pts=[bi,start]; ang0=np.angle(start-bj)
    for k in range(1,17): pts.append(bj+r*np.exp(1j*(ang0+direc*2*np.pi*k/16)))
    pts.append(bi); return pts
def main():
    ys=[y for y in range(6) for _ in range(prof[y])]
    fixed=np.array([0.31+0.17j,-0.52+0.44j,0.13-0.61j])
    Uall=np.load(f'mono_sols_{TYPE}.npy'); order=np.load(f'covers{TYPE}_order.npy'); Uknown=np.load(f'covers{TYPE}_sols.npy')
    A=Uall[:200,:16]; L,_,_,_=np.linalg.lstsq(A,np.ones(len(A)),rcond=None)
    S=System(ys,fixed,L); B0=homB(); Wfull=B0[ys]
    def polish(U):
        for it in range(6):
            F,J,_=S.FJ(U,np.broadcast_to(Wfull,(len(U),12,2)))
            dx=np.linalg.solve(J,F[:,:,None])[:,:,0]; U=U-dx
        return U
    act=np.load(f'braid_act_{TYPE}.npy'); gens=json.load(open(f'braid_gens_{TYPE}.json'))
    sel=list(range(0,3000,150))  # 20 covers in order array
    classes0=[int(order[t]) for t in sel]; U0=Uknown[sel]
    print('classes0',classes0)
    # pair pos0(B3=-1) pos1(B0=0): gen0=(0,1), gen1=(1,0)
    for moveB,aroundB,direc,label in [(3,0,1,'B3 around B0 CCW'),(3,0,-1,'B3 around B0 CW'),(0,3,1,'B0 around B3 CCW'),(0,3,-1,'B0 around B3 CW')]:
        pts=lasso_pts(BVAL[moveB],BVAL[aroundB],direc)
        U=U0.copy(); okall=np.ones(len(U),bool)
        for pa,pb in zip(pts[:-1],pts[1:]):
            Wa=B0.copy();Wb=B0.copy();Wa[moveB]=hom(pa);Wb[moveB]=hom(pb)
            # phase align Wb to Wa
            ph=np.vdot(Wa[moveB],Wb[moveB]); 
            if abs(ph)>0: Wb[moveB]*=np.conj(ph)/abs(ph)
            U,ok,st=track_par(S,U,Wa[ys],Wb[ys],h0=0.1); okall&=ok
        U=polish(U); cls=identify(U)
        print(label,'ok',okall.sum(),'cls',cls)
        for gi in [0,1]:
            pred=[int(act[gi,c]) for c in classes0]
            print('  gen',gi,gens[gi],'match',sum(1 for a,b in zip(cls,pred) if a==b),'/',len(cls))
if __name__=='__main__': main()
