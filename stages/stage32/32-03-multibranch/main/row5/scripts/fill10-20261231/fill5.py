"""4倍精度の追跡（q/qtrack）で、足りない置換の組へ移る組みひもの道をたどる（2026-12-31）。
usage: python3 fill5.py c6_PROF.pkl maxhours nworkers"""
import sys
_b=sys.argv[1]; _h=sys.argv[2]; NW=int(sys.argv[3]) if len(sys.argv)>3 else 3
sys.argv=['fill4.py',_b,_h]
src=open('/tmp/fill/fill4.py').read(); exec(src.split('\nFINY=')[0])
sys.path.insert(0,'/tmp/fill'); from qwrap import qrun
sys.path.insert(0,'/tmp/audit')
import itertools, concurrent.futures as cfu
exec(open('/tmp/audit/rejudge.py').read().split('out=[]')[0])
R1,R2=0.3137+0.2718j,-0.5772+1.4142j
mobL=lambda z: complex((z-R1)/(z-R2))
KD=[k for k in range(len(ys)) if ys[k]==(0 if prof[0]>0 else 1)][0]
def crit_of(u):
    p,q,cc=S.unpack(u[None]); return cc[0]
def Wd_from(u,odd):
    W=np.array([mobL(complex(float(a),float(b))) for y in [2,3,4,5] for a,b in odd[y][0]])
    if any(odd[y][1] for y in [2,3,4,5]): return None,None
    return W,mobL(crit_of(u)[KD])
def jl(a,b,c,d):
    lam=((a-c)*(b-d))/((a-d)*(b-c)); return 256*(lam**2-lam+1)**3/(lam**2*(lam-1)**2)
def fp(W,d):
    v=sorted([jl(*q) for q in itertools.combinations(W,4)],key=lambda z:(round(z.real,3),round(z.imag,3)))
    w=sorted([jl(d,*q) for q in itertools.combinations(W,3)],key=lambda z:(round(z.real,3),round(z.imag,3)))
    return np.array([sum(v),sum(np.array(v)**2)/1e6,sum(w),sum(np.array(w)**2)/1e6])
def par_qrun(U,cf):
    if len(U)==0: return []
    ch=[list(range(i,len(U),NW)) for i in range(NW)]
    out=[None]*len(U)
    with cfu.ThreadPoolExecutor(NW) as ex:
        futs={ex.submit(qrun,S,ys,[U[i] for i in c],cf):c for c in ch if c}
        for f in futs:
            for i,r in zip(futs[f],f.result()): out[i]=r
    return out
# fingerprints of known covers (quad Newton at B0 + odd points)
FPS=[]
kl=list(known); Uk=renorm(np.array([known[c] for c in kl]),B0)
for c,r in zip(kl,par_qrun(list(Uk),[B0])):
    if r and r[0]:
        W,d=Wd_from(r[2],r[4])
        if W is not None: FPS.append(fp(W,d))
log('fingerprints of known covers',len(FPS),'of',len(kl))
def isnew(f): return not any(np.max(np.abs(f-g)/np.maximum(1,np.abs(g)))<1e-6 for g in FPS)
FINY=[y for y in ORDER if y!=1]
FAMS=os.environ.get('FAMS','in').split(',')
LIB=[(ym,yc,fam,ccw) for fam in FAMS for ym in FINY for yc in FINY if ym!=yc for ccw in (True,False)]
CALF=OUT+'/cal_'+b[:-4]+'.pkl'
CAL=pickle.load(open(CALF,'rb')) if os.path.exists(CALF) else {}
cfs=list(known)
def usable(keys):
    if not keys: return False
    kk=[k for k in keys if isinstance(k,tuple)]
    return len(kk)==1
for lt in LIB:
    if lt in CAL and (usable(CAL[lt]) or CAL.get(('q',)+lt) or ('word',)+lt in CAL): continue
    srcs=[cfs[k] for k in rng.choice(len(cfs),2*NW,replace=False)]
    U=renorm(np.array([known[c] for c in srcs]),B0); res=par_qrun(list(U),loop_cfgs(*lt)); keys=None; nobs=0
    for c,r in zip(srcs,res):
        if not r or not r[0]: continue
        t=tup_of(r[2])[0]
        if t is None: continue
        nobs+=1; pr=predicted(c); ks={kk for kk,v in pr.items() if v==t}
        if t==c: ks.add('id')
        keys=ks if keys is None else keys&ks
    CAL[lt]=sorted(keys,key=str) if keys else None; CAL[('q',)+lt]=True
    log('qcal',lt,'obs',nobs,'keys',CAL[lt]); pickle.dump(CAL,open(CALF,'wb'))
from orb import hmove as _hm
def _apply(s_,w):
    for k_,e_ in w: s_=_hm(s_,k_,e_)
    return s_
def _inv(w): return tuple((k_,1-e_) for k_,e_ in reversed(w))
def wpred(c,wk):
    w,kk_,e_=wk; s_=_apply(to_seq(c),w); s_=_hm(s_,kk_,e_); s_=_hm(s_,kk_,e_); s_=_apply(s_,_inv(w)); return md.canon(from_seq(s_))[0]
def pred_lt(c,lt):
    if ('word',)+lt in CAL: return wpred(c,CAL[('word',)+lt])
    keys=CAL.get(lt)
    if not keys: return None
    kk=[k for k in keys if isinstance(k,tuple)]
    if len(kk)!=1: return None
    return predicted(c)[kk[0]]
t0=time.time(); tried=set(); nnew=0; JUD=[]
while missing and time.time()-t0<maxh*3600:
    jobs={}
    for lt in LIB:
        if pred_lt(cfs[0],lt) is None: continue
        for cf in known:
            if (cf,lt) in tried: continue
            im=pred_lt(cf,lt)
            if im in missing: jobs.setdefault(lt,{}).setdefault(im,[]).append(cf)
    if not jobs: log('no calibrated loop reaches a missing tuple'); break
    lt=max(jobs,key=lambda k:len(jobs[k])); targets=jobs[lt]; key=CAL.get(('word',)+lt) or [k for k in CAL[lt] if isinstance(k,tuple)][0]
    pairs=[(im,v[0]) for im,v in targets.items()][:3*NW]
    srcs=[c for im,c in pairs]
    for c in srcs: tried.add((c,lt))
    U=renorm(np.array([known[c] for c in srcs]),B0)
    res=par_qrun(list(U),loop_cfgs(*lt))
    got=0; nok=0
    for (im,c),r in zip(pairs,res):
        if not r or not r[0]: continue
        nok+=1; u=r[2]; t=tup_of(u)[0]; how='tuple'
        W,d=Wd_from(u,r[4])
        if W is None: continue
        f=fp(W,d)
        if t is None:
            if im in missing and isnew(f): t=im; how='predicted+newfp'
            else: continue
        if t not in missing: continue
        if not isnew(f): log('  WARNING: tuple missing but fingerprint known'); continue
        missing.discard(t); known[t]=u; FPS.append(f); nnew+=1; got+=1
        try: jr=judge(W,d)
        except Exception as e: jr=None
        k=len(glob.glob(OUT+'/q_'+b[:-4]+'_*.pkl'))
        pickle.dump({'tuple':t,'u':u,'uq':r[3],'odd':r[4],'W':W,'d':d,'how':how,'src':c,'loop':lt,'key':key,'judge':jr,'prof':prof},open(OUT+'/q_%s_%04d.pkl'%(b[:-4],k),'wb'))
        log('  NEW',how,'judge',None if jr is None else 's=%.2e e1=%.1e'%(jr['s'],jr['e1']))
    log('loop',lt,'targets',len(targets),'tracked',len(srcs),'ok',nok,'new',got,'missing',len(missing),'t=%.0fs'%(time.time()-t0))
log('done missing',len(missing),'new',nnew)
pickle.dump(sorted(missing),open(OUT+'/missing_'+b,'wb'))
