#!/usr/bin/env python3
"""Fetch missing 121233 classes via braid lasso from known preimages.
Adapted from fetch_missing.py; L recovered from known sols (no mono file).
Saves fetched121233.npz (classes, sols, legs); does not overwrite covers.
Env: RADIUS, H0STEP, MAXATTEMPT, TARGETS (comma classes)
"""
import numpy as np, itertools, json, os, sys
from mono_own import System, track_par, homB, theta_of
from identify111333 import Tracker, loop_path, match_perm, Z0

TYPE = '121233'
O = [3,0,5,2,1,4]; prof = [int(c) for c in TYPE]
ang = [prof[O[k]] for k in range(6)]
BVAL = [0j, None, 1+0j, -1+0j, 1j, -1j]
def comp(a,b): return tuple(a[b[i]] for i in range(7))
def inv(a):
    r=[0]*7
    for i,v in enumerate(a): r[v]=i
    return tuple(r)
def cyc(a):
    seen=[0]*7; lens=[]
    for i in range(7):
        if not seen[i]:
            j=i; l=0
            while not seen[j]: seen[j]=1; j=a[j]; l+=1
            lens.append(l)
    return tuple(sorted(lens, reverse=True))
H0 = (1,0,3,2,4,5,6)
CENT = [s for s in itertools.permutations(range(7)) if comp(comp(s,H0),inv(s))==H0]
def canonical(h):
    pairs=[]; fixed=[]; seen=[0]*7
    for i in range(7):
        if seen[i]: continue
        if h[0][i]==i: fixed.append(i); seen[i]=1
        else: pairs.append((i,h[0][i])); seen[i]=seen[h[0][i]]=1
    if len(pairs)!=2 or len(fixed)!=3: return None
    s=[0]*7; s[pairs[0][0]]=0; s[pairs[0][1]]=1; s[pairs[1][0]]=2; s[pairs[1][1]]=3
    for i,v in enumerate(fixed): s[v]=4+i
    s=tuple(s); si=inv(s); h=tuple(comp(comp(s,gg),si) for gg in h)
    return min(tuple(comp(comp(t,gg),inv(t)) for gg in h) for t in CENT)
reps=[tuple(tuple(int(ch) for ch in p) for p in line.split())
      for line in open(f'nielsen_{TYPE}_reps.txt')]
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
        if [cyc(x) for x in h]!=EXPECTED: out.append(-1); continue
        out.append(index.get(canonical(h),-2))
    return out
def hom(z):
    if z is None: return np.array([1,0],complex)
    v=np.array([z,1],complex); return v/np.linalg.norm(v)
def lasso_pts(moveB,aroundB,direc,r):
    bi,bj=BVAL[moveB],BVAL[aroundB]
    if bi is not None and bj is not None:
        start=bj+r*(bi-bj)/abs(bi-bj); pts=[bi,start]; a0=np.angle(start-bj)
        n=int(os.environ.get('NPTS','12'))
        for k in range(1,n+1): pts.append(bj+r*np.exp(1j*(a0+direc*2*np.pi*k/n)))
        pts.append(bi); return pts
    if bi is None:
        start=bj+r; pts=[None,start]; a0=0.0
        n=int(os.environ.get('NPTS','12'))
        for k in range(1,n+1): pts.append(bj+r*np.exp(1j*(a0+direc*2*np.pi*k/n)))
        pts.append(None); return pts
    R=3.0; start=R*(bi/abs(bi) if bi!=0 else 1); pts=[bi,start]; a0=np.angle(start)
    n=int(os.environ.get('NPTS','12'))
    for k in range(1,n+1): pts.append(R*np.exp(1j*(a0+direc*2*np.pi*k/n)))
    pts.append(bi); return pts

def main():
    ys=[y for y in range(6) for _ in range(prof[y])]
    fixed=np.array([0.31+0.17j,-0.52+0.44j,0.13-0.61j])
    order=np.load(f'covers{TYPE}_order.npy'); Uknown=np.load(f'covers{TYPE}_sols.npy')
    legs=np.load(f'covers{TYPE}_legs.npy').astype(complex)
    A=Uknown[:500,:16]
    L,_,_,_=np.linalg.lstsq(A,np.ones(len(A)),rcond=None)
    print('L residual',np.abs(Uknown[:,:16]@L-1).max(),flush=True)
    S=System(ys,fixed,L); B0=homB(); Wfull=B0[ys]
    def polish(U):
        for it in range(8):
            F,J,_=S.FJ(U,np.broadcast_to(Wfull,(len(U),12,2)))
            dx=np.linalg.solve(J,F[:,:,None])[:,:,0]; U=U-dx
        return U
    h0=float(os.environ.get('H0STEP','0.1'))
    def apply_lasso(U,moveB,aroundB,direc,r):
        pts=lasso_pts(moveB,aroundB,direc,r); okall=np.ones(len(U),bool)
        for pa,pb in zip(pts[:-1],pts[1:]):
            Wa=B0.copy(); Wb=B0.copy(); Wa[moveB]=hom(pa); Wb[moveB]=hom(pb)
            ph=np.vdot(Wa[moveB],Wb[moveB])
            if abs(ph)>0: Wb[moveB]*=np.conj(ph)/abs(ph)
            U,ok,st=track_par(S,U,Wa[ys],Wb[ys],h0=h0,hmin=1e-11,dmax=float(os.environ.get('DMAX','0.03')))
            okall&=ok
        return polish(U),okall
    act=np.load(f'braid_act_{TYPE}.npy')
    gens=[tuple(g) for g in json.load(open(f'braid_gens_{TYPE}.json'))]
    sols={int(c):Uknown[i] for i,c in enumerate(order)}
    legs_dict={int(c):legs[i] for i,c in enumerate(order)}
    # load previously fetched
    if os.path.exists('fetched121233.npz'):
        z=np.load('fetched121233.npz')
        for c,u,lg in zip(z['classes'],z['sols'],z['legs']):
            sols[int(c)]=u; legs_dict[int(c)]=lg
        print('loaded fetched',len(z['classes']),flush=True)
    missing=sorted(set(range(len(reps)))-set(sols))
    if os.environ.get('TARGETS'):
        missing=[int(x) for x in os.environ['TARGETS'].split(',') if int(x) in missing]
    print('known',len(sols),'missing',missing,flush=True)
    radii=[float(x) for x in os.environ.get('RADII','0.22,0.12,0.35,0.06').split(',')]
    maxatt=int(os.environ.get('MAXATTEMPT','60'))
    for m in missing:
        cands=[]
        for gi,g in enumerate(gens):
            for s in np.nonzero(act[gi]==m)[0]:
                s=int(s)
                if s in sols:
                    lg=legs_dict[s]
                    cands.append((float(min(abs(lg[2]),abs(lg[5]))),s,gi))
        cands.sort(reverse=True)
        print('target',m,'cands',len(cands),'best',[round(c[0],8) for c in cands[:5]],flush=True)
        got=False; attempt=0
        for r in radii:
            if got: break
            for cd,start,gi in cands:
                if attempt>=maxatt: break
                attempt+=1
                i,j=gens[gi]
                if i<j: movePos,aroundPos,direc=i,j,1
                else: movePos,aroundPos,direc=j,i,-1
                try:
                    U,ok=apply_lasso(sols[start][None].copy(),O[movePos],O[aroundPos],
                                      -direc if BVAL[O[aroundPos]] is None else direc,r)
                    th=theta_of(S,U[0])
                    known_legs=np.array([legs_dict[c] for c in sorted(sols)])
                    if th is not None and np.linalg.norm(known_legs-th,axis=1).min()<1e-8:
                        cls=['known-legs']
                    else:
                        cls=identify(U)
                except Exception as e:
                    print(f' att{attempt} r={r} start{start} gen{gens[gi]} EXC {e}',flush=True)
                    continue
                print(f' att{attempt} r={r} start{start} cond{cd:.2e} gen{gens[gi]} -> {cls} ok{bool(ok[0])}',flush=True)
                if cls==[m]:
                    sols[m]=U[0]; legs_dict[m]=theta_of(S,U[0]); got=True
                    print(' FETCHED',m,'legs',legs_dict[m],flush=True)
                    break
        print('fetched' if got else 'FAILED',m,flush=True)
        fetched=sorted(set(sols)-set(int(c) for c in order))
        if fetched:
            np.savez('fetched121233.npz',classes=np.array(fetched),
                     sols=np.array([sols[c] for c in fetched]),
                     legs=np.array([legs_dict[c] for c in fetched]))
    print('final known',len(sols),'missing',sorted(set(range(len(reps)))-set(sols)))
if __name__=='__main__': main()
