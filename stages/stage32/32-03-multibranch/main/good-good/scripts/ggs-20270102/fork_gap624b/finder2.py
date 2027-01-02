# Cover finder v2 for m=6 large tuples: random batched Newton (as covers6.py) but points are read off the
# Newton unknowns directly (double points = roots of D_c, simple points = roots of H_c/D_c^2), close points are
# allowed, and every new candidate is certified at once (double Krawczyk, else fixed-point Krawczyk, certx.py).
# Degenerate (singular) solutions fail certification and are dropped.
import sys, pickle, time, itertools, numpy as np
sys.path.insert(0,'/tmp/gg2/fork_gap624'); sys.path.insert(0,'/tmp/gg2/fork_gap624b')
m=6; TL=float(sys.argv[1]); ONLY=[int(x) for x in sys.argv[2].split(',')]; SEED=int(sys.argv[3]) if len(sys.argv)>3 else 7
OUT=sys.argv[4] if len(sys.argv)>4 else None
cs=open('/tmp/gg2/fork_gap624/covers6.py').read()
pre=cs.split('out={}')[0].replace('rng=np.random.default_rng(12345)',f'rng=np.random.default_rng({SEED})')
sab=cs[cs.index('def setupAB'):cs.index('def tt_short')]
sys.argv=['covers6.py','6']; g={}; exec(compile(pre+'\n'+sab,'covers6_part','exec'),g)
cx=open('/tmp/gg2/fork_gap624b/certx.py').read().split("if __name__=='__main__':")[0]
sys.argv=['certx.py','6','0']; h={}; exec(compile(cx,'certx_part','exec'),h)
D=h['D']; gc=h['g']   # gc: cert.py namespace
hur=g['hur']; reps=g['reps']; elems=g['elems']; act=g['act']; Bh=g['Bh']; key_of=g['key_of']
def tt_short(tt): return [sum(x==2 for x in c) for c in tt]
tt=[k for k in reps if tt_short(k)==ONLY][0]; cnt=hur[tt]
br=[i for i in range(6) if g['ind'][tt[i]]>0]
norms=[g['setupAB'](tt,A,B2) for A in br for B2 in br if A!=B2]
stab=[(p,E) for p,E in elems.items() if act(p,tt)==tt]
def chord(a,b): return gc['chord'](a,b)
def points_from_X(X,A,Bb,M,Mi,rest):
    na=m-2; a=X[:na]; b=X[na:2*na]
    GA=np.concatenate([[0,0,1],a])[::-1]; GB=np.concatenate([[1],b,[0,0]])[::-1]
    Pp=Mi[0,0]*GA+Mi[0,1]*GB; Qq=Mi[1,0]*GA+Mi[1,1]*GB
    fib={}
    for (c,wn,wd) in rest: fib[c]=fib.get(c,0)+1
    p=2*na; Dc={}
    for c in sorted(fib):
        k=fib[c]; Dc[c]=np.concatenate([X[p:p+k],[1]])[::-1]; p+=k   # descending, monic
    pts=[]
    for c in range(6):
        v0,v1=Bh[c]; H=v1*Pp-v0*Qq
        dbl=[]; den=np.array([1.0+0j])
        if c in Dc:
            dr=np.roots(Dc[c]) if len(Dc[c])>1 else np.array([],complex); dbl+=list(dr)
            den=np.polymul(Dc[c],Dc[c])
        if c==A: dbl.append(0j); den=np.polymul(den,[1,0,0])
        inf2=(c==Bb)
        Ht=H.copy()
        if inf2: Ht=Ht[2:]   # degree m-2 (top two coefficients vanish)
        q,r=np.polydiv(Ht,den)
        if np.abs(r).max()>1e-7*(1+np.abs(Ht).max()): return None
        sr=np.roots(q) if len(q)>1 else np.array([],complex)
        nd=len(dbl)+(1 if inf2 else 0)
        if 2*nd+len(sr)!=m or nd!=sum(1 for x in tt[c] if x==2): return None
        for z in dbl: pts.append((c,2,z))
        if inf2: pts.append((c,2,np.inf))
        for z in sr: pts.append((c,1,z))
    if len(pts)!=4*m+2: return None
    zs=[z for _,_,z in pts]
    for i in range(len(zs)):
        for j in range(i):
            if chord(zs[i],zs[j])<1e-9: return None
    return pts
import os
NOCERT=os.environ.get('NOCERT')=='1'
def certify_pts(pts):
    if NOCERT: return True,None,None,pts,'none'
    # returns (ok, tight point disks (centres, radii) in a normalised coordinate, labels, mults)
    for attempt in range(3):
        pn=gc['normalize'](pts); S=gc['Sys'](pn)
        try: x=gc['newton'](S,gc['initial'](S))
        except Exception: continue
        if not np.all(np.isfinite(x)): continue
        if np.abs(S.F(D(x,0.0)).c).max()>1e-9: continue
        for rr in (1e-13,1e-12,1e-11,1e-10,1e-9):
            rho=np.full(S.n,rr); ok,q=gc['krawczyk'](S,x,rho)
            if ok: break
        if ok:
            Pd,lam=S.unpack(D(x,rho)); Pd=gc['stack'](Pd)
            lamok=all(not np.any(np.abs(lam[c].c)<=lam[c].r) for c in lam)
            ii,jj=np.triu_indices(len(pn),1)
            if lamok and np.all(gc['disjoint'](Pd[ii],Pd[jj])): return True,Pd.c.copy(),Pd.r.copy(),pn,'dbl'
        # fixed-point Krawczyk
        try:
            okx,qx,xx,fm,cond,SX=h['certify'](S,x,1e-40)
        except Exception: continue
        if not okx: continue
        Pp,lam=SX.unpack([h['X'](a.re,a.im,1e-40) for a in xx])
        lamok=all(not (abs(lam[c].c())*(1-1e-14)<=lam[c].r) for c in lam)
        nP=len(Pp)
        if lamok and all(h['disjointX'](Pp[a],Pp[b]) for a in range(nP) for b in range(a)):
            cd=[p.err_to_double() for p in Pp]
            pn2=[(c,k,z) for (c,k,_),(z,_) in zip(pn,cd)]
            return True,np.array([z for z,_ in cd]),np.array([r for _,r in cd]),pn2,'fx'
    return False,None,None,None,None
found=[]   # dicts
def nkey(pts): return key_of([z for _,_,z in pts],[c if k==1 else 6+c for c,k,_ in pts])
def known(kv): return any(abs(kv-f['k'])<1e-7*(1+abs(kv)) for f in found)
def add_cover(pts):
    kv=nkey(pts)
    if known(kv): return 0
    ok,c,r,pn,how=certify_pts(pts)
    if not ok: return -1
    kv=nkey(pn)
    if known(kv): return 0
    found.append(dict(k=kv,pts=pn,c=c,r=r,how=how)); nnew=1
    for p,(Mt,cf) in stab:   # sigma∘F: same source points, labels permuted (and conjugated)
        pi=[(p[cc],k,(np.conj(z) if cf else z)) for cc,k,z in pn]
        kv2=nkey(pi)
        if known(kv2): continue
        ok2,c2,r2,pn2,how2=certify_pts(pi)
        if ok2:
            kv2=nkey(pn2)
            if not known(kv2): found.append(dict(k=kv2,pts=pn2,c=c2,r=r2,how=how2)); nnew+=1
    return nnew
t1=time.time(); it=0; tries=0; nfail=0; seen=set(); last=0
print('tuple',ONLY,'count',cnt,'stab',len(stab),flush=True)
while len(found)<(int(os.environ.get('NSEED','0')) or cnt) and time.time()-t1<TL:
    A,Bb,M,Mi,rest=norms[it%len(norms)]; it+=1
    Xs=g['newton_batch'](rest,2000); tries+=2000
    for X in Xs:
        abk=(A,Bb)+tuple(np.round(X[:2*(m-2)],7))
        if abk in seen: continue
        seen.add(abk)
        pts=points_from_X(X,A,Bb,M,Mi,rest)
        if pts is None: continue
        r=add_cover(pts)
        if r<0: nfail+=1
    if it%10==0 or len(found)!=last:
        print('  ..',len(found),'/',cnt,'tries',tries,'certfail',nfail,'fx',sum(f['how']=='fx' for f in found),round(time.time()-t1,1),flush=True); last=len(found)
print('RESULT',ONLY,len(found),cnt,'tries',tries,'certfail',nfail,'fx',sum(f['how']=='fx' for f in found),round(time.time()-t1,1),flush=True)
pickle.dump(dict(tt=tt,cnt=cnt,found=found),open(OUT or '/tmp/gg2/fork_gap624b/found_%s.pkl'%''.join(map(str,ONLY)),'wb'))
