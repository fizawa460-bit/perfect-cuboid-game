#!/usr/bin/env python3
import numpy as np, itertools, sys, json, os
from collections import deque
from mono_own import System, track_par, homB, theta_of
from identify111333 import Tracker, loop_path, match_perm, Z0
TYPE=sys.argv[1] if len(sys.argv)>1 else '112233'
MODE=sys.argv[2] if len(sys.argv)>2 else 'fetch'
O=[3,0,5,2,1,4]; prof=[int(c) for c in TYPE]; ang=[prof[O[k]] for k in range(6)]
BVAL=[0j,None,1+0j,-1+0j,1j,-1j]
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
def hom(z):
    if z is None: return np.array([1,0],complex)
    v=np.array([z,1],complex); return v/np.linalg.norm(v)
def lasso_pts(moveB,aroundB,direc,r=float(os.environ.get('RADIUS','0.22'))):
    bi,bj=BVAL[moveB],BVAL[aroundB]
    if bi is not None and bj is not None:
        start=bj+r*(bi-bj)/abs(bi-bj); pts=[bi,start]; a0=np.angle(start-bj)
        for k in range(1,33): pts.append(bj+r*np.exp(1j*(a0+direc*2*np.pi*k/32)))
        pts.append(bi); return pts
    if bi is None:  # inf around finite bj: small circle around bj
        start=bj+r; pts=[None,start]; a0=0.0
        for k in range(1,33): pts.append(bj+r*np.exp(1j*(a0+direc*2*np.pi*k/32)))
        pts.append(None); return pts
    # finite bi around inf: large circle radius 3
    R=3.0; start=R*(bi/abs(bi) if bi!=0 else 1); pts=[bi,start]; a0=np.angle(start)
    for k in range(1,25): pts.append(R*np.exp(1j*(a0+direc*2*np.pi*k/24)))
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
    def apply_lasso(U,moveB,aroundB,direc):
        pts=lasso_pts(moveB,aroundB,direc); okall=np.ones(len(U),bool)
        for pa,pb in zip(pts[:-1],pts[1:]):
            Wa=B0.copy();Wb=B0.copy();Wa[moveB]=hom(pa);Wb[moveB]=hom(pb)
            ph=np.vdot(Wa[moveB],Wb[moveB])
            if abs(ph)>0: Wb[moveB]*=np.conj(ph)/abs(ph)
            U,ok,st=track_par(S,U,Wa[ys],Wb[ys],h0=float(os.environ.get('H0','0.02')),hmin=1e-10,dmax=1e-2); okall&=ok
        return polish(U),okall
    act=np.load(f'braid_act_{TYPE}.npy'); gens=[tuple(g) for g in json.load(open(f'braid_gens_{TYPE}.json'))]
    sols={int(c):Uknown[i] for i,c in enumerate(order)}
    if MODE=='calib-inf':
        sel=list(range(0,3000,150)); classes0=[int(order[t]) for t in sel]; U0=Uknown[sel]
        # pos3=B2(1), pos4=B1(inf): gen24=(3,4) gen25=(4,3)
        for moveB,aroundB,direc,label in [(1,2,1,'inf around 1 CCW'),(1,2,-1,'inf around 1 CW'),(2,1,1,'1 around inf CCW(large)'),(2,1,-1,'1 around inf CW(large)')]:
            U,ok=apply_lasso(U0.copy(),moveB,aroundB,direc); cls=identify(U)
            print(label,'ok',int(ok.sum()),'cls',cls)
            for gi in [24,25]:
                pred=[int(act[gi,c]) for c in classes0]
                print(' gen',gi,gens[gi],'match',sum(1 for a,b in zip(cls,pred) if a==b),'/',len(cls))
        return
    # fetch missing via BFS path (dist1 expected, general path supported)
    known=set(sols); missing=sorted(set(range(len(reps)))-known)
    print('known',len(known),'missing',missing,flush=True)
    dist={c:0 for c in known}; prev={}; dq=deque(known)
    while dq:
        c=dq.popleft()
        for gi in [g for g,(i,j) in enumerate(gens) if abs(i-j)==1]:
            d=int(act[gi,c])
            if d not in dist: dist[d]=dist[c]+1;prev[d]=(c,gi);dq.append(d)
    legs_dict={}
    if os.path.exists(f'covers{TYPE}_legs.npy'):
        _lg=np.load(f'covers{TYPE}_legs.npy',allow_pickle=True)
        if len(_lg)==len(order): legs_dict={int(c):np.array(_lg[i],dtype=complex) for i,c in enumerate(order)}
    for m in missing:
        path=[];c=m
        while c in prev:
            p,gi=prev[c];path.append((p,gi,c));c=p
        path.reverse()
        print('target',m,'path',[(p,gens[gi],d) for p,gi,d in path],flush=True)
        # try several starting predecessors / variants: use path start cover, also other known preimages under last gen
        starts=[path[0][0]]
        # add alternative preimages for full path by BFS tree alternatives: known c with act[path0gi,c]==path[0][2]
        gi0=path[0][1]
        alt=[int(c) for c in np.nonzero(act[gi0]==path[0][2])[0] if int(c) in sols and int(c)!=starts[0]]
        starts+=alt[:9]
        got=False
        for st in starts:
            U=sols[st][None].copy(); cur=st; okall=True
            for p,gi,d in path:
                i,j=gens[gi]
                # gen (i,j) i<j = Aij = CCW lasso pos i around pos j; i>j = inverse = CW
                if i<j: movePos,aroundPos,direc=i,j,1
                else: movePos,aroundPos,direc=j,i,-1
                U,ok=apply_lasso(U,O[movePos],O[aroundPos],-direc if BVAL[O[aroundPos]] is None else direc); okall=bool(ok[0])
                cls=identify(U)
                print(f' start {st} gen {gens[gi]} expect {d} got {cls} ok {okall}',flush=True)
                if cls!=[d]: break
                cur=d
            else:
                if cur==m:
                    sols[m]=U[0]; th=theta_of(S,U[0]); legs_dict[m]=th; got=True
                    print(' fetched',m,'legs',th,flush=True); break
        if not got: print(' FAILED',m,flush=True)
        order2=sorted(sols)
        np.save(f'covers{TYPE}_sols.npy',np.array([sols[c] for c in order2]))
        np.save(f'covers{TYPE}_order.npy',np.array(order2))
        if len(legs_dict)==len(sols):
            np.save(f'covers{TYPE}_legs.npy',np.array([legs_dict[c] for c in order2]))
    print('final',len(sols),'missing',sorted(set(range(len(reps)))-set(sols)))
if __name__=='__main__': main()
