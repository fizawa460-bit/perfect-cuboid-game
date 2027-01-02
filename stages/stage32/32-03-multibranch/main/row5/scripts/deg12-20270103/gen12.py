"""次数 n の種数2 の形の脚を、種と組みひもの道（4倍精度の追跡）で全部作る（2027-01-02）。
usage: python3 gen11.py n t0,..,t5 hours nworkers"""
import sys,os,time,pickle,glob,itertools,numpy as np
n=int(sys.argv[1]); prof=tuple(int(c) for c in sys.argv[2].split(',')); HOURS=float(sys.argv[3]); NW=int(sys.argv[4])
sys.argv=['x']; exec(open('/tmp/fill/qleg.py').read())
import concurrent.futures as cfu
sys.path.insert(0,'/tmp/fill'); from orb import ORDER,to_seq,from_seq,orbit,hmove
exec(open('/tmp/fill/qmonow.py').read().split("if __name__")[0])
import monodromy as md
_argv=sys.argv; sys.argv=['x','0','0','1']
from mono import analyse, analyse_loose
import covers as _cov, seed as _seed
sys.argv=_argv
OUT='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/genus2/gen%d_%s'%(n,''.join(map(str,prof))); os.makedirs(OUT,exist_ok=True)
LOG=open(OUT+'/log.txt','a')
def log(*a):
    s=time.strftime('%H:%M:%S ',time.gmtime())+' '.join(str(x) for x in a); print(s,flush=True); LOG.write(s+'\n'); LOG.flush()
S=sysfor(n,prof); ys=list(S.ys); B0=homB(); rng=np.random.default_rng(int(time.time())%10000)
_cov.rng=rng
FINV=dict(md.FIN); W0=md.W0; STEP=0.02
def densify(pts):
    out=[pts[0]]
    for a,b_ in zip(pts[:-1],pts[1:]):
        k=max(1,int(np.ceil(abs(b_-a)/STEP)))
        for t in range(1,k+1): out.append(a+(b_-a)*t/k)
    return out
def loop_cfgs(ym,yc,fam,ccw,rho=0.33,m=14):
    v=FINV[ym]; c=FINV[yc]; pts=[v]
    for s in np.linspace(0,1,5)[1:]: pts.append(v+(W0-v)*s)
    d=(W0-c)/abs(W0-c); e=c+rho*d
    for s in np.linspace(0,1,5)[1:]: pts.append(W0+(e-W0)*s)
    a0=np.angle(d); sg=1 if ccw else -1
    for k in range(1,m+1): pts.append(c+rho*np.exp(1j*(a0+sg*2*np.pi*k/m)))
    pts=pts+pts[:-m][::-1]; pts=densify(pts); cf=[]
    for z in pts:
        W=B0.copy(); W[ym,0]=z; cf.append(W)
    return cf
import numpy as _np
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
            if it == 2: good &= (nd < 1e-10 + 0.1 * d_first) | (nd < 1e-8)
            up = up - dx
        good &= np.isfinite(nd) & (d_first < dmax)
        g = A[good]; b = A[~good]
        u[g] = up[good]; s[g] = s1[good]; h[g] = np.minimum(h[g] * 1.8, 0.25)
        h[b] *= 0.5; ok[b[h[b] < hmin]] = False
        done[g[s[g] >= 1 - 1e-14]] = True
    return u, ok, steps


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

def run_loop_d(U,cf):
    U=np.array(U); ok=np.ones(len(U),bool)
    for si,(Wa,Wb) in enumerate(zip(cf[:-1],cf[1:])):
        if ok.any() and si%8==0: U[ok]=renorm(U[ok],Wa)
        U2,o,st=track2(S,U[ok],Wa,Wb)
        if (~o).any():
            idx=np.nonzero(ok)[0][~o]; U3,o3,_=track2(S,U[idx],Wa,Wb,h0=0.002,hmin=1e-12,dmax=1e-2)
            U2[~o]=U3; o[~o]=o3
        U[ok]=U2; ok[np.nonzero(ok)[0][~o]]=False
    if ok.any(): U[ok]=renorm(U[ok],B0)
    return U,ok

KEYS=pickle.load(open('/tmp/fill/loopkeys.pkl','rb'))
def _apply(s_,w):
    for k_,e_ in w: s_=hmove(s_,k_,e_)
    return s_
def _inv(w): return tuple((k_,1-e_) for k_,e_ in reversed(w))
def pred(c,lt):
    kind,v=KEYS[lt]; s_=to_seq(c)
    if kind=='word':
        w,kk,e=v; s_=_apply(s_,w); s_=hmove(s_,kk,e); s_=hmove(s_,kk,e); s_=_apply(s_,_inv(w))
    else:
        i,j,inv,var=v; assert j==i+1; s_=hmove(s_,i,inv); s_=hmove(s_,i,inv)
    return md.canon(from_seq(s_))[0]
def par_qrun(U,cf):
    with cfu.ThreadPoolExecutor(NW) as ex:
        return list(ex.map(lambda u: qrun(S,ys,[u],cf,n,timeout=180)[0], U))
def tup_quad(uq):
    t,msg=qtuple(uq,n=n,prof=prof); return t
# ---- load known
known={}   # canon tuple -> (u double, uq, odd)
for f in sorted(glob.glob(OUT+'/leg_*.pkl')):
    D=pickle.load(open(f,'rb')); known[D['tuple']]=(D['u'],D['uq'],D['odd'])
def save(t,u,uq,odd,how):
    k=len(glob.glob(OUT+'/leg_*.pkl'))
    pickle.dump({'tuple':t,'u':u,'uq':uq,'odd':odd,'how':how,'n':n,'prof':prof},open(OUT+'/leg_%05d_%d.pkl'%(k,os.getpid()),'wb'))
# ---- seeds
L=S.L
tries=0
EXPECT=int(os.environ.get('EXPECT','1'))
def covered():
    U=set()
    for k in known:
        if k not in U: U|=set(orbit(k))
    return U
COV=covered() if known else set()
while len(COV)<EXPECT and tries<400:
    tries+=1
    raw=_seed.seq_seed(n,prof,S.fixed,L,rng,starts=20,verbose=False)
    cand=[]
    for u_,assign,cc_ in raw:
        xg=u_[:2*n+2]
        an0=analyse(xg[:n+1],xg[n+1:],n,prof,cc_,list(assign)) or analyse_loose(xg[:n+1],xg[n+1:],n,prof,cc_,list(assign))
        if an0 is None: continue
        try: cand.append(to_u(S,n,xg,an0,rng))
        except Exception: pass
    if not cand: continue
    res=par_qrun(cand,[B0])
    for u,r in zip(cand,res):
        if not r or not r[0]: continue
        t=tup_quad(r[3])
        if t is not None and t not in known:
            known[t]=(r[2],r[3],r[4]); save(t,r[2],r[3],r[4],'seed')
            if t not in COV: COV|=set(orbit(t)); log('seed in new orbit; covered',len(COV))
log('known',len(known))
allT=covered(); log('covered tuples',len(allT),'expected',EXPECT,'seed tries',tries)
missing=allT-set(known)
LIB=list(KEYS)
tried=set(); t0=time.time()
while missing and time.time()-t0<HOURS*3600:
    jobs={}
    for lt in LIB:
        for c in known:
            if (c,lt) in tried: continue
            im=pred(c,lt)
            if im in missing: jobs.setdefault(lt,{}).setdefault(im,c)
    if not jobs: log('no job reaches a missing tuple'); break
    lt=max(jobs,key=lambda k:len(jobs[k])); pairs=list(jobs[lt].items())[:40]
    for im,c in pairs: tried.add((c,lt))
    U=[known[c][0] for im,c in pairs]
    cf=loop_cfgs(*lt)
    try: Ud,okd=run_loop_d(U,cf)
    except Exception: Ud,okd=np.array(U),np.zeros(len(U),bool)
    # double results -> quad Newton at B0 (and odd points); failures -> quad tracking
    res=[None]*len(pairs)
    idx_d=[i for i in range(len(pairs)) if okd[i]]
    if idx_d:
        rq=par_qrun([Ud[i] for i in idx_d],[B0])
        for i,r in zip(idx_d,rq): res[i]=r if (r and r[0]) else None
    idx_q=[i for i in range(len(pairs)) if res[i] is None]
    if idx_q:
        rq=par_qrun([U[i] for i in idx_q],cf)
        for i,r in zip(idx_q,rq): res[i]=r
    got=0; nok=0; wrong=0
    with cfu.ThreadPoolExecutor(NW) as ex:
        TQ=list(ex.map(lambda r: tup_quad(r[3]) if (r and r[0]) else None, res))
    for (im,c),r,tq in zip(pairs,res,TQ):
        if not r or not r[0]: continue
        nok+=1; t=tq
        if t is None: continue
        if t!=im: wrong+=1
        if t in missing:
            missing.discard(t); known[t]=(r[2],r[3],r[4]); save(t,r[2],r[3],r[4],('track',c,lt)); got+=1
    log('double ok',int(okd.sum()),'of',len(pairs)); log('loop',lt,'targets',len(jobs[lt]),'tracked',len(pairs),'ok',nok,'new',got,'pred-mismatch',wrong,'known',len(known),'missing',len(missing),'t=%.0fs'%(time.time()-t0))
log('done known',len(known),'missing',len(missing))
