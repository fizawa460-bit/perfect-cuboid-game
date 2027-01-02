import sys, pickle, time, numpy as np
sys.path.insert(0,'/tmp/gg2/fork_gap624b')
from track import *
ONLY=[int(x) for x in sys.argv[1].split(',')]; TL=float(sys.argv[2]); SEEDF=sys.argv[3]; OUT=sys.argv[4]
cs=open('/tmp/gg2/fork_gap624/covers6.py').read()
pre=cs.split('rng=np.random.default_rng')[0]
sys.argv=['covers6.py','6']; g={}; exec(compile(pre,'covers6_part','exec'),g)
hur=g['hur']; reps=g['reps']; elems=g['elems']; act=g['act']
def tt_short(tt): return [sum(x==2 for x in c) for c in tt]
tt=[k for k in reps if tt_short(k)==ONLY][0]; cnt=hur[tt]
stab=[(p,E) for p,E in elems.items() if act(p,tt)==tt]
labs=[];mults=[]
for c in range(6):
    nd=sum(1 for x in tt[c] if x==2); ns=m-2*nd
    labs+=[c]*nd+[c]*ns; mults+=[2]*nd+[1]*ns
T=Track(labs,mults); KL=[c if k==1 else 6+c for c,k in zip(labs,mults)]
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
    Z,fix,fv=build(zlist); Z,res=newton(T,Z,W0,fix,fv,it=10)
    _,J,_=T.FJ(Z,W0,fix,fv)
    with np.errstate(all='ignore'):
        cd=np.array([np.linalg.cond(j) if np.all(np.isfinite(j)) else np.inf for j in J])
    res=np.where(cd<1e10,res,np.inf)
    return Z,res
sd=pickle.load(open(SEEDF,'rb'))
seedpts=[f['pts'] for f in sd['found']]
sols={}  # key -> z (canonical points)
def addsols(Z,res,tag=''):
    good=np.isfinite(res)&(res<1e-9)
    if not good.any(): return 0
    Zg=Z[good]; zl=[z for z in (canon([(labs[i],mults[i],zz[i]) for i in range(NP)]) for zz in Zg[:,:NP]) if z is not None]
    # min separation check (reject collisions)
    keep=[]
    for z in zl:
        dd=np.abs(z[:,None]-z[None,:])+np.eye(NP)*9
        if dd.min()>1e-9: keep.append(z)
    if not keep: return 0
    K=keys_batch(np.array(keep),KL); new=0
    for k,z in zip(K,keep):
        if not np.isfinite(k): continue
        if any(abs(k-k2)<1e-2*(1+abs(k)) and same(z,sols[k2]) for k2 in sols): continue
        sols[k]=z; new+=1
    return new
CLS={}
for i in range(NP): CLS.setdefault((labs[i],mults[i]),[]).append(i)
def chd(a,b): return 2*np.abs(a-b)/np.sqrt((1+np.abs(a)**2)*(1+np.abs(b)**2))
def mobius3(p,q):   # Mobius sending p[0..2] to q[0..2]; returns function
    def T(a,b,c,t): return ((t-a)*(c-b))/((t-b)*(c-a))
    def Ti(a,b,c,l): return (a*(c-b)-l*(b*(c-a)))/((c-b)-l*(c-a))
    return lambda t: Ti(q[0],q[1],q[2],T(p[0],p[1],p[2],t))
def same(z1,z2):
    order=sorted(range(NP),key=lambda i:len(CLS[(labs[i],mults[i])]))
    ref=[order[0]]
    for i in order[1:]:
        if len(ref)==3: break
        if all(chd(z1[i],z1[r])>0.05 for r in ref): ref.append(i)
    if len(ref)<3: return False
    dz2=chd(z2[:,None],z2[None,:])+np.eye(NP)*9; tol=1e-3*dz2.min()
    cand=[CLS[(labs[r],mults[r])] for r in ref]
    for a in cand[0]:
        for b in cand[1]:
            if b==a: continue
            for c in cand[2]:
                if c in (a,b): continue
                with np.errstate(all='ignore'): w=mobius3(z1[ref],z2[[a,b,c]])(z1)
                if not np.all(np.isfinite(w)): continue
                okk=True
                for key,idx in CLS.items():
                    D_=chd(w[idx][:,None],z2[idx][None,:])
                    if not np.all((D_<tol).sum(1)==1) or not np.all((D_<tol).sum(0)==1): okk=False; break
                if okk: return True
    return False
def stabclose():
    new=0
    for p,(Mt,cf) in stab:
        zl=[]
        for z in list(sols.values()):
            pts=[(p[labs[i]],mults[i],(np.conj(z[i]) if cf else z[i])) for i in range(NP)]
            zz=canon(pts)
            if zz is not None: zl.append(zz)
        if zl:
            Z,res=polish(zl); new+=addsols(Z,res)
    return new
t0=time.time()
Z,res=polish([z for z in (canon(p) for p in seedpts) if z is not None]); print('seeds',len(seedpts),'polished ok',int(np.sum(res<1e-9)),flush=True)
addsols(Z,res); stabclose(); print('start',len(sols),'/',cnt,flush=True)
loops=[(c,d) for c in (2,3,4,5) for d in (0,2,3,4,5) if d!=c]
done_pairs=set(); rnd=0
while len(sols)<cnt and time.time()-t0<TL:
    rnd+=1; before=len(sols)
    for (c,d) in loops:
        if time.time()-t0>TL or len(sols)>=cnt: break
        items=list(sols.items())
        zl=[z for k,z in items if (k,c,d) not in done_pairs]
        if not zl: continue
        for k,z in items: done_pairs.add((k,c,d))
        Z,fix,fv=build(zl); Z,res=newton(T,Z,W0,fix,fv,it=8)
        okm=res<1e-9; Z=Z[okm]; fix=fix[okm]; fv=fv[okm]
        path=loop_path(c,d)
        # track in batches; drop failures inside track by splitting
        Zr,alive=track(T,Z.copy(),fix,fv,c,path)
        Zout=[Zr[alive]] if alive.any() else []
        nn=0
        for Zr in Zout:
            ww=W0.copy(); F,_,_=T.FJ(Zr,ww,fix[:len(Zr)] if False else None,None) if False else (None,None,None)
        for Zr in Zout:
            zl2=[z for z in (canon([(labs[i],mults[i],zz[i]) for i in range(NP)]) for zz in Zr[:,:NP]) if z is not None]
            Z2,res2=polish(zl2); nn+=addsols(Z2,res2)
        nn+=stabclose() if nn else 0
        print(f'  loop c{c} d{d} tracked {len(Z)} ok {sum(len(x) for x in Zout)} new {nn} total {len(sols)}/{cnt} t {time.time()-t0:.0f}',flush=True)
    if len(sols)==before: print('no growth in round',rnd,flush=True); break
print('RESULT',ONLY,len(sols),cnt,round(time.time()-t0,1),flush=True)
pickle.dump(dict(tt=tt,cnt=cnt,labs=labs,mults=mults,sols=list(sols.values())),open(OUT,'wb'))
