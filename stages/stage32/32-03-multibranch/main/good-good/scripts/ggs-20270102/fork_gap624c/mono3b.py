# Monodromy closure with robust dedupe (dedup.Keeper). Seeds: random batched Newton (covers6.newton_batch) read
# off as points, polished in the points formulation (track.Track), kept if residual<1e-9 and cond<1e10.
# Usage: python3 mono2.py T TL OUT [seedsec]
import sys, pickle, time, os, numpy as np
sys.path.insert(0,'/tmp/gg2/fork_gap624'); sys.path.insert(0,'/tmp/gg2/fork_gap624b'); sys.path.insert(0,'/tmp/gg2/fork_gap624c')
from track import *
from dedup import Classes, Keeper
from track2 import track_path
ONLY=[int(x) for x in sys.argv[1].split(',')]; TL=float(sys.argv[2]); OUT=sys.argv[3]; SEEDT=float(sys.argv[4]) if len(sys.argv)>4 else 120
INIT=sys.argv[5] if len(sys.argv)>5 else None
BATCH=int(os.environ.get('BATCH','600'))
cs=open('/tmp/gg2/fork_gap624/covers6.py').read()
pre=cs.split('out={}')[0]
sab=cs[cs.index('def setupAB'):cs.index('def tt_short')]
sys.argv=['covers6.py','6']; g={}; exec(compile(pre+'\n'+sab,'covers6_part','exec'),g)
hur=g['hur']; reps=g['reps']; elems=g['elems']; act=g['act']; Bh=g['Bh']
def tt_short(tt): return [sum(x==2 for x in c) for c in tt]
tt=[k for k in reps if tt_short(k)==ONLY][0]; cnt=hur[tt]
stab=[(p,E) for p,E in elems.items() if act(p,tt)==tt]
labs=[];mults=[]
for c in range(6):
    nd=sum(1 for x in tt[c] if x==2); ns=m-2*nd
    labs+=[c]*nd+[c]*ns; mults+=[2]*nd+[1]*ns
T=Track(labs,mults); C=Classes(labs,mults); KP=Keeper(C,res=float(os.environ.get('KRES','1e-5')),tol=float(os.environ.get('KTOL','1e-7')))
fp=open('/tmp/gg2/fork_gap624b/finder2.py').read()
pfx=fp[fp.index('def points_from_X'):fp.index('import os')]
ns={'np':np,'m':m,'Bh':Bh,'tt':tt,'chord':lambda a,b: (2*abs(a-b)/np.sqrt((1+abs(a)**2)*(1+abs(b)**2)) if (a!=np.inf and b!=np.inf) else (0 if a==b else 2/np.sqrt(1+abs(b if a==np.inf else a)**2)))}
exec(pfx,ns); points_from_X=ns['points_from_X']
br=[i for i in range(6) if g['ind'][tt[i]]>0]
norms=[g['setupAB'](tt,A,B2) for A in br for B2 in br if A!=B2]
def canon(pts):
    if any(not np.isfinite(z) for _,_,z in pts):
        fz=np.array([z for _,_,z in pts if np.isfinite(z)])
        z0=fz.mean()+0.37+0.21j
        while np.min(np.abs(fz-z0))<0.2*np.abs(fz).max(): z0=z0*1.3+0.5
        pts=[(c,k,(0j if not np.isfinite(z) else 1/(z-z0))) for c,k,z in pts]
    out=[]
    for c in range(6):
        for k in (2,1):
            out+=[z for cc,kk,z in pts if cc==c and kk==k]
    z=np.array(out,complex)
    if not (len(z)==NP and np.all(np.isfinite(z))): return None
    z=z-z.mean(); z=z/np.abs(z).max(); return z
def mkfix(z):
    i=int(np.argmax(np.abs(z))); j=int(np.argmax(np.abs(z-z[i])))
    d=np.minimum(np.abs(z-z[i]),np.abs(z-z[j])); d[[i,j]]=-1; k=int(np.argmax(d)); return [i,j,k]
def lam_of(z):
    s=[sum(mults[i]*z[i] for i in range(NP) if labs[i]==c) for c in range(6)]
    l1=(s[2]-s[0])/(s[1]-s[2]); w=W0
    return [l1]+[1+w[c]*l1 for c in (2,3,4,5)]
def build(zlist):
    Z=np.array([np.concatenate([z,lam_of(z)]) for z in zlist])
    fix=np.array([mkfix(z) for z in zlist]); fv=np.array([z[f] for z,f in zip(zlist,fix)])
    return Z,fix,fv
def polish(zlist):
    if not zlist: return np.zeros((0,NP+5),complex),np.zeros(0)
    Z,fix,fv=build(zlist)
    with np.errstate(all='ignore'):
        Z,res=newton(T,Z,W0,fix,fv,it=12)
        _,J,_=T.FJ(Z,W0,fix,fv)
        cd=np.array([np.linalg.cond(j) if np.all(np.isfinite(j)) else np.inf for j in J])
    res=np.where(cd<1e10,res,np.inf)
    return Z,res
def addZ(Z,res):
    good=np.isfinite(res)&(res<1e-9)
    zl=[]
    for zz in Z[good][:,:NP]:
        z=canon([(labs[i],mults[i],zz[i]) for i in range(NP)])
        if z is None: continue
        dd=np.abs(z[:,None]-z[None,:])+np.eye(NP)*9
        if dd.min()>1e-9: zl.append(z)
    if not zl: return 0
    n,_=KP.add_batch(np.array(zl)); return n
def stabclose(start):
    new=0
    for p,(Mt,cf) in stab:
        if all(v==i for i,v in enumerate(p)) and not cf: continue
        zl=[]
        for z in KP.z[start:]:
            zz=canon([(p[labs[i]],mults[i],(np.conj(z[i]) if cf else z[i])) for i in range(NP)])
            if zz is not None: zl.append(zz)
        Z,res=polish(zl); new+=addZ(Z,res)
    return new
t0=time.time(); log=open(OUT+'.log','w')
def pr(*a):
    s=' '.join(str(x) for x in a); print(s,flush=True); log.write(s+'\n'); log.flush()
pr('tuple',ONLY,'classes',cnt,'stab',len(stab),'ref seq',C.seq,'ntri',len(C.triples))
# seeding
if INIT:
    Z0,res0=polish([np.array(z) for z in pickle.load(open(INIT,'rb'))['sols']]); pr('init',addZ(Z0,res0)); stabclose(0)
it=0; tries=0
while time.time()-t0<SEEDT and len(KP.z)<cnt:
    A,Bb,M,Mi,rest=norms[it%len(norms)]; it+=1
    Xs=g['newton_batch'](rest,2000); tries+=2000; zl=[]
    for X in Xs:
        pts=points_from_X(X,A,Bb,M,Mi,rest)
        if pts is None: continue
        z=canon(pts)
        if z is not None: zl.append(z)
    if zl:
        b=len(KP.z); Z,res=polish(zl); n=addZ(Z,res)
        if n: stabclose(b)
pr('seeds',len(KP.z),'tries',tries,'t',round(time.time()-t0,1))
loops=[(c,d,dirn) for dirn in (1,-1) for c in (2,3,4,5) for d in (0,2,3,4,5) if d!=c]
done=set(); fails={}; rnd=0
while len(KP.z)<cnt and time.time()-t0<TL:
    rnd+=1; before=len(KP.z)
    for (c,d,dirn) in loops:
        if time.time()-t0>TL or len(KP.z)>=cnt: break
        todo=[i for i in range(len(KP.z)) if (i,c,d,dirn) not in done and fails.get((i,c,d,dirn),0)<2]
        if not todo: continue
        path=loop_path(c,d)
        if dirn<0: path=path[::-1]
        for s0 in range(0,len(todo),BATCH):
            part=todo[s0:s0+BATCH]
            Z,fix,fv=build([KP.z[i] for i in part])
            with np.errstate(all='ignore'):
                Z,res=newton(T,Z,W0,fix,fv,it=8)
            okm=res<1e-9; idx=np.array(part)[okm]; Z=Z[okm]; fix=fix[okm]; fv=fv[okm]
            if len(Z)==0: continue
            hmin=1e-4 if rnd==1 else 1e-6
            with np.errstate(all='ignore'):
                Zr,alive=track_path(T,Z.copy(),fix,fv,c,path,hmin=hmin)
            for i,a in zip(idx,alive):
                if a: done.add((i,c,d,dirn))
                else: fails[(i,c,d,dirn)]=fails.get((i,c,d,dirn),0)+1
            zl=[]
            for zz in Zr[alive][:,:NP]:
                z=canon([(labs[i],mults[i],zz[i]) for i in range(NP)])
                if z is not None: zl.append(z)
            b=len(KP.z); Z2,res2=polish(zl); nn=addZ(Z2,res2)
            if nn: nn+=stabclose(b)
            pr(f'  loop c{c} d{d} dir{dirn} batch {len(part)} alive {int(alive.sum())} new {nn} total {len(KP.z)}/{cnt} t {time.time()-t0:.0f}')
    if len(KP.z)==before and not any(v<2 for v in fails.values()): pr('no growth in round',rnd); break
    if len(KP.z)==before and rnd>=3: pr('no growth in round',rnd); break
pr('RESULT',ONLY,len(KP.z),cnt,round(time.time()-t0,1))
pickle.dump(dict(tt=tt,cnt=cnt,labs=labs,mults=mults,sols=list(KP.z)),open(OUT,'wb'))
