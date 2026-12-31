"""次数10 の足りない置換の組を、隣の組の脚から特定の組みひもの道で追跡して作る（2026-12-31）。
usage: python3 fill.py c6_PROF.pkl [maxhours]"""
import sys,os,time,pickle,glob,itertools,numpy as np
WK='/tmp/g2/wk/speedup-20261118'; sys.path.insert(0,WK)
_argv=list(sys.argv); sys.argv=['x','0','0','1']
import mono
from mono import System, track, homB, analyse, analyse_loose
import monodromy as md, seed as _seed, covers as _cov
sys.argv=_argv
sys.path.insert(0,'/tmp/fill'); from orb import ORDER,to_seq,from_seq,Aij,orbit
S_='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/genus2'
OUT=S_+'/fill10'; os.makedirs(OUT,exist_ok=True)
b=sys.argv[1]; maxh=float(sys.argv[2]) if len(sys.argv)>2 else 10
prof=tuple(int(c) for c in b[3:9]); n=10
rng=np.random.default_rng(7); _cov.rng=rng
fixed=np.array([0.31+0.17j,-0.52+0.44j,0.13-0.61j])
L=rng.normal(size=2*(n+1))+1j*rng.normal(size=2*(n+1))
S=System(n,prof,fixed,L); ys=list(S.ys); B0=homB()
LOG=open(OUT+'/log_'+b[:-4]+'.txt','a')
def log(*a):
    s=time.strftime('%H:%M:%S ',time.gmtime())+' '.join(str(x) for x in a); print(s,flush=True); LOG.write(s+'\n'); LOG.flush()
def an_of(u):
    p,q,cc=S.unpack(u[None]); return analyse(p[0],q[0],n,prof,cc[0],ys) or analyse_loose(p[0],q[0],n,prof,cc[0],ys)
def frame(p):
    Mt=np.array([[p[0],p[1]],[1,1]],complex); lm=np.linalg.solve(Mt,np.array([p[2],1])); return Mt*lm
def to_u(x2,an2):
    crit=[z for y in range(6) for z in an2[y][1]]; ysl=[y for y in range(6) for z in an2[y][1]]
    if any(z is None for z in crit): return None
    crit=np.array(crit,complex); ysl=np.array(ysl)
    groups=[[k for k in range(len(crit)) if ysl[k]==y] for y in range(6)]
    for trial in range(8):
        idx=[]; used=set()
        for y in S.ys:
            cand=[k for k in groups[y] if k not in used]
            k=cand[0] if trial==0 else cand[rng.integers(len(cand))]; used.add(k); idx.append(k)
        cs=crit[idx]
        try: T=frame(cs[:3])@np.linalg.inv(frame(S.fixed))
        except np.linalg.LinAlgError: continue
        p,q=x2[:n+1],x2[n+1:]
        P2,Q2=_seed.moebius_poly(p,T,n),_seed.moebius_poly(q,T,n)
        xx=np.concatenate([P2,Q2]); xx=xx/(xx@S.L)
        Ti=np.linalg.inv(T); cnew=(Ti[0,0]*cs+Ti[0,1])/(Ti[1,0]*cs+Ti[1,1])
        u=np.concatenate([xx,cnew[3:]])
        for _ in range(6):
            F,J,_=S.FJ(u[None],B0[None]); r=np.linalg.norm(F)/(1+np.abs(u).max())
            if r<1e-11: break
            try: u=u-np.linalg.solve(J[0],F[0])
            except np.linalg.LinAlgError: break
        F,J,_=S.FJ(u[None],B0[None]); r=np.linalg.norm(F)/(1+np.abs(u).max())
        if r<1e-9: return u
    return None
_src_step=open(WK+'/monodromy.py').read()
exec(_src_step[_src_step.index('def _step'):_src_step.index('def follow')].replace('depth > 14','depth > 28'),md.__dict__)
TUPFAIL=[0]
def tup_of(U):
    U=np.atleast_2d(U); p,q,_=S.unpack(U); out=[]
    for k in range(len(U)):
        res=None
        for tr in range(12):
            pk,qk=p[k],q[k]
            if tr>0:
                a=rng.normal(size=4)+1j*rng.normal(size=4); T=np.array([[1,a[1]*0.3],[a[2]*0.3,1]],complex) if tr<6 else np.array([[a[0],a[1]],[a[2],a[3]]])
                pk,qk=_seed.moebius_poly(pk,T,n),_seed.moebius_poly(qk,T,n); sc=max(np.abs(pk).max(),np.abs(qk).max()); pk,qk=pk/sc,qk/sc
            try:
                t=md.tuples(pk[None],qk[None])[0]
                if md.check(t,prof): res=md.canon(t)[0]; break
            except Exception: pass
        if res is None: TUPFAIL[0]+=1
        out.append(res)
    return out
# ---- known covers: one per canon tuple
T=pickle.load(open('/tmp/fill/tup_'+b,'rb'))
known={}
for f in sorted(glob.glob(OUT+'/new_'+b[:-4]+'_*.pkl'))+sorted(glob.glob(OUT+'/q_'+b[:-4]+'_*.pkl')):
    d=pickle.load(open(f,'rb')); known[d['tuple']]=d['u']
cache={}
for cf,lst in T.items():
    if cf is None or cf in known: continue
    for (f,k) in lst[:4]:
        if f not in cache: cache[f]=pickle.load(open(f,'rb'))
        x,an,au=cache[f]['covers'][k]
        if an is None: continue
        u=to_u(np.array(x,complex),an)
        if u is None: continue
        if tup_of(u)[0]==cf: known[cf]=u; break
del cache
orbs=pickle.load(open('/tmp/fill/orb_'+b,'rb')) if os.path.exists('/tmp/fill/orb_'+b) else None
gen=max(orbs,key=len) if orbs else orbit(next(iter(known)))
allT=set(gen); missing=allT-set(known)
log(b,'known',len(known),'orbit',len(allT),'missing',len(missing),'(known not in orbit',len(set(known)-allT),')')
# ---- geometric loops: point at sequence position j (finite) goes around position i along the lassos
FINV=dict(md.FIN); W0=md.W0
def loop_cfgs_in(ym,yc,ccw=True,rho=0.33,m=14):
    v=FINV[ym]; c=FINV[yc]
    pts=[v]
    for s in np.linspace(0,1,5)[1:]: pts.append(v+(W0-v)*s)
    d=(W0-c)/abs(W0-c); e=c+rho*d
    for s in np.linspace(0,1,5)[1:]: pts.append(W0+(e-W0)*s)
    a0=np.angle(d); sg=1 if ccw else -1
    for k in range(1,m+1): pts.append(c+rho*np.exp(1j*(a0+sg*2*np.pi*k/m)))
    back=pts[:-m][::-1]; pts=pts+back
    pts=densify(pts)
    pts=densify(pts)
    cfgs=[]
    for z in pts:
        W=B0.copy(); W[ym,0]=z; cfgs.append(W)
    return cfgs
def renorm(U,W):
    out=[]
    for u in U:
        p,q,cc=S.unpack(u[None]); p,q,cc=p[0],q[0],cc[0]
        lab=np.array(ys); best=None
        g0=[k for k in range(len(cc)) if lab[k]==ys[0]]
        for trial in range(60):
            idx=[];used=set()
            for y in ys:
                cand=[k for k in range(len(cc)) if lab[k]==y and k not in used]
                k=cand[0] if trial==0 else cand[rng.integers(len(cand))]; used.add(k); idx.append(k)
            cs=cc[idx]
            try:
                T=frame(cs[:3])@np.linalg.inv(frame(S.fixed)); Ti=np.linalg.inv(T)
            except np.linalg.LinAlgError: continue
            cnew=(Ti[0,0]*cs+Ti[0,1])/(Ti[1,0]*cs+Ti[1,1]); Dm=np.abs(cnew[:,None]-cnew[None]); np.fill_diagonal(Dm,np.inf); sc=max(1,np.abs(cnew).max())/Dm.min()
            if best is None or sc<best[0]: best=(sc,T,cnew)
        sc,T,cnew=best
        P2,Q2=_seed.moebius_poly(p,T,n),_seed.moebius_poly(q,T,n)
        xx=np.concatenate([P2,Q2]); xx=xx/(xx@S.L); v=np.concatenate([xx,cnew[3:]])
        for _ in range(4):
            F,J,_=S.FJ(v[None],W[None]); 
            try: v=v-np.linalg.solve(J[0],F[0])
            except np.linalg.LinAlgError: break
        out.append(v)
    return np.array(out)
def run_loop(U,ym,yc,fam,ccw):
    cf=loop_cfgs(ym,yc,fam,ccw); U=np.array(U); ok=np.ones(len(U),bool)
    for si,(Wa,Wb) in enumerate(zip(cf[:-1],cf[1:])):
        if ok.any() and si%8==0: U[ok]=renorm(U[ok],Wa)
        U2,o,st=track(S,U[ok],Wa,Wb)
        if (~o).any():
            idx=np.nonzero(ok)[0][~o]; U3,o3,_=track(S,U[idx],Wa,Wb,h0=0.002,hmin=1e-12,dmax=1e-2)
            U2[~o]=U3; o[~o]=o3
        U[ok]=U2; ok[np.nonzero(ok)[0][~o]]=False
    if ok.any(): U[ok]=renorm(U[ok],B0)
    return U,ok
FLOOR=1e-8
def track2(S, u, Wa, Wb, h0=0.05, hmin=1e-7, dmax=1e-4):
    """track u (N,m) from Wa to Wb (each (6,2)); returns u_end, ok mask, number of steps"""
    N = len(u); u = u.copy(); s = np.zeros(N); h = np.full(N, h0); ok = np.ones(N, bool); done = np.zeros(N, bool)
    Wa = np.broadcast_to(Wa, (N,) + Wa.shape[-2:]); Wb = np.broadcast_to(Wb, (N,) + Wb.shape[-2:])
    WA0, WB0 = Wa, Wb; steps = 0
    sc = lambda v: 1 + np.abs(v).max(1)
    while True:
        A = np.nonzero(~done & ok)[0]
        if len(A) == 0: break
        steps += 1
        ua = u[A]; sa = s[A]; ha = np.minimum(h[A], 1 - sa)
        Wa, Wb = WA0[A], WB0[A]; dW = Wb - Wa
        # RK4 predictor of du/ds = -J^{-1} F_W.dW
        def vel(uu, ss):
            WW = Wa + ss[:, None, None] * (Wb - Wa)
            _, J, Fd = S.FJ(uu, WW, dW)
            return -np.linalg.solve(J, Fd[:, :, None])[:, :, 0]
        try:
            k1 = vel(ua, sa); k2 = vel(ua + ha[:, None] / 2 * k1, sa + ha / 2)
            k3 = vel(ua + ha[:, None] / 2 * k2, sa + ha / 2); k4 = vel(ua + ha[:, None] * k3, sa + ha)
        except np.linalg.LinAlgError:
            k1 = k2 = k3 = k4 = np.zeros_like(ua)
        up = ua + ha[:, None] / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        s1 = sa + ha; W1 = Wa + s1[:, None, None] * (Wb - Wa)
        # Newton corrector, 3 steps; accept if contracting and first correction small
        d_first = None; good = np.isfinite(up).all(1)
        for it in range(3):
            F, J, _ = S.FJ(up, W1)
            try: dx = np.linalg.solve(J, F[:, :, None])[:, :, 0]
            except np.linalg.LinAlgError: dx = np.full_like(up, np.nan)
            nd = np.linalg.norm(dx, axis=1) / sc(up)
            if it == 0: d_first = nd
            if it == 2: good &= (nd < 1e-10 + 0.1 * d_first) | (nd < FLOOR)
            up = up - dx
        good &= np.isfinite(nd) & (d_first < dmax)
        g = A[good]; b = A[~good]
        u[g] = up[good]; s[g] = s1[good]; h[g] = np.minimum(h[g] * 1.8, 0.25)
        h[b] *= 0.5; ok[b[h[b] < hmin]] = False
        done[g[s[g] >= 1 - 1e-14]] = True
    return u, ok, steps


track=track2
FINP=[k for k in range(6) if ORDER[k]!=1]
def predicted_old(cf):
    s=to_seq(cf); out={}
    for i,j in itertools.combinations(FINP,2):
        for inv in (0,1):
            out[(i,j,inv)]=md.canon(from_seq(Aij(s,i,j,inv)))[0]
    return out
def save(cf,u,how):
    an=an_of(u); p,q,cc=S.unpack(u[None])
    k=len(glob.glob(OUT+'/new_'+b[:-4]+'_*.pkl'))
    pickle.dump({'tuple':cf,'u':u,'x':np.concatenate([p[0],q[0]]),'an':an,'how':how,'prof':prof},open(OUT+'/new_%s_%d_%04d.pkl'%(b[:-4],os.getpid(),k),'wb'))

STEP=0.02
def densify(pts):
    out=[pts[0]]
    for a,b_ in zip(pts[:-1],pts[1:]):
        k=max(1,int(np.ceil(abs(b_-a)/STEP)))
        for t in range(1,k+1): out.append(a+(b_-a)*t/k)
    return out
def ray_dir(z): return z/abs(z) if abs(z)>1e-9 else W0/abs(W0)
def loop_cfgs(ym,yc,fam,ccw,rho=0.33,m=14,Ro=2.2):
    if fam=='in': return loop_cfgs_in(ym,yc,ccw,rho,m)
    v=FINV[ym]; c=FINV[yc]; dv=ray_dir(v); dc=ray_dir(c) if abs(c)>1e-9 else np.exp(1j*np.pi/4)
    pts=[v]
    for s in np.linspace(0,1,5)[1:]: pts.append(v+(Ro*dv-v)*s)
    a1=np.angle(dv); a2=np.angle(dc); sg=1 if fam=='out+' else -1
    da=(sg*(a2-a1))%(2*np.pi); 
    K=max(2,int(np.ceil(da/(np.pi/10))))
    for k in range(1,K+1): pts.append(Ro*np.exp(1j*(a1+sg*da*k/K)))
    e=c+rho*dc
    for s in np.linspace(0,1,5)[1:]: pts.append(Ro*dc+(e-Ro*dc)*s)
    a0=np.angle(dc); sgn=1 if ccw else -1
    for k in range(1,m+1): pts.append(c+rho*np.exp(1j*(a0+sgn*2*np.pi*k/m)))
    back=pts[:-m][::-1]; pts=pts+back
    pts=densify(pts)
    cfgs=[]
    for z in pts:
        W=B0.copy(); W[ym,0]=z; cfgs.append(W)
    return cfgs
def hm(s,i,inv):
    from orb import hmove; return hmove(s,i,inv)
def Aij2(s,i,j,inv,var):
    bits=[(var>>(k-i-1))&1 for k in range(i+1,j)]
    for k in range(i+1,j): s=hm(s,k,1-bits[k-i-1])
    s=hm(s,i,inv); s=hm(s,i,inv)
    for k in range(j-1,i,-1): s=hm(s,k,bits[k-i-1])
    return s
def predicted(cf):
    s=to_seq(cf); out={}
    for i,j in itertools.combinations(FINP,2):
        for inv in (0,1):
            for var in range(2**max(0,j-i-1)):
                out[(i,j,inv,var)]=md.canon(from_seq(Aij2(s,i,j,inv,var)))[0]
    return out

FINY=[y for y in ORDER if y!=1]
FAMS=sys.argv[3].split(',') if len(sys.argv)>3 else ['in']
LIB=[(ym,yc,fam,ccw) for fam in FAMS for ym in FINY for yc in FINY if ym!=yc for ccw in (True,False)]
CALF=OUT+'/cal_'+b[:-4]+'.pkl'
CAL=pickle.load(open(CALF,'rb')) if os.path.exists(CALF) else {}
t0=time.time(); tried=set(); nnew=0
def run_and_collect(srcs,lt):
    global nnew
    U,ok=run_loop([known[c] for c in srcs],*lt); obs=[]
    for c,u,o in zip(srcs,U,ok):
        if not o: continue
        t=tup_of(u)[0]
        if t is None or t not in allT: continue
        obs.append((c,t))
        if t in missing:
            missing.discard(t); known[t]=u; save(t,u,(c,lt)); nnew+=1
    return obs,int(ok.sum())
cfs=list(known)
for lt in LIB:
    if lt in CAL: continue
    srcs=[cfs[k] for k in rng.choice(len(cfs),8,replace=False)]
    obs,nok=run_and_collect(srcs,lt)
    keys=None
    for c,t in obs:
        pr=predicted(c); ks={kk for kk,v in pr.items() if v==t}
        if t==c: ks.add('id')
        keys=ks if keys is None else keys&ks
    CAL[lt]=sorted(keys,key=str) if keys else None
    log('cal',lt,'ok',nok,'/8 keys',CAL[lt],'missing',len(missing))
    pickle.dump(CAL,open(CALF,'wb'))
while missing and time.time()-t0<maxh*3600:
    jobs={}
    for lt,keys in CAL.items():
        if lt not in LIB or not keys: continue
        kk=[k for k in keys if isinstance(k,tuple)]
        if not kk: continue
        for cf in known:
            if (cf,lt) in tried: continue
            im=predicted(cf)[kk[0]]
            if im in missing: jobs.setdefault(lt,{}).setdefault(im,[]).append(cf)
    if not jobs: log('no calibrated loop reaches a missing tuple'); break
    lt=max(jobs,key=lambda k:len(jobs[k])); targets=jobs[lt]
    srcs=list(dict.fromkeys(c for v in targets.values() for c in v[:2]))[:40]
    for c in srcs: tried.add((c,lt))
    m0=len(missing); obs,nok=run_and_collect(srcs,lt)
    log('loop',lt,'targets',len(targets),'tracked',len(srcs),'ok',nok,'new',m0-len(missing),'missing',len(missing),'t=%.0fs'%(time.time()-t0))
log('done missing',len(missing),'new',nnew)
pickle.dump(sorted(missing),open(OUT+'/missing_'+b,'wb'))
