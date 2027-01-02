# Krawczyk certification of degree-m covers branched over B={0,inf,1,-1,i,-i} with all crit simple,
# distinctness via Mobius-invariant fingerprint, and rigorous progression test.
import sys, pickle, itertools, time, numpy as np
sys.path.insert(0,'/tmp/gg2/fork_cert')
from disk import D, disjoint, stack, matvec_rad, u, SAFE
m=int(sys.argv[1])
d=pickle.load(open(f'/tmp/gg2/fork_m5/covers{m}.pkl','rb'))
hur=pickle.load(open('/tmp/gg2/fork_m5/hur.pkl','rb'))[m]
Bh=[(0,1),(1,0),(1,1),(-1,1),(1j,1),(-1j,1)]
def roots_mult(H,tol=2e-4):
    Ht=np.trim_zeros(H,'f'); deg=len(Ht)-1
    r=np.roots(Ht); used=[False]*len(r); out=[]
    for i in range(len(r)):
        if used[i]: continue
        cl=[j for j in range(len(r)) if not used[j] and abs(r[j]-r[i])<tol*(1+abs(r[i]))]
        for j in cl: used[j]=True
        out.append((np.mean(r[cl]),len(cl)))
    if deg<m: out.append((np.inf,m-deg))
    return out
def config(P,Q,tt):
    pts=[]
    for c in range(6):
        v0,v1=Bh[c]; rm=roots_mult(v1*P-v0*Q)
        assert tuple(sorted([k for _,k in rm],reverse=True))==tt[c]
        for z,k in rm: pts.append((c,k,z))
    assert len(pts)==4*m+2
    return pts
def chord(a,b):
    if a==np.inf and b==np.inf: return 0
    if a==np.inf: return 2/np.sqrt(1+abs(b)**2)
    if b==np.inf: return 2/np.sqrt(1+abs(a)**2)
    return 2*abs(a-b)/np.sqrt((1+abs(a)**2)*(1+abs(b)**2))
rng=np.random.default_rng(1)
def normalize(pts,ntry=3000):
    # choose Mobius y -> 1/(y-z0) (then affine) maximizing the min pairwise separation of the 4m+2 points relative to their spread
    zs=np.array([np.inf if z==np.inf else z for _,_,z in pts],complex)
    fin=np.isfinite(zs)
    best=None
    scale=np.abs(zs[fin]).max()+1
    cand=list((rng.normal(size=ntry)+1j*rng.normal(size=ntry))*scale*np.exp(rng.normal(size=ntry)))
    # also candidates near each point (to blow up clusters)
    for z in zs[fin]:
        for _ in range(20): cand.append(z+(rng.normal()+1j*rng.normal())*10**rng.uniform(-3,0))
    for z0 in cand:
        if np.any(np.abs(zs[fin]-z0)<1e-9): continue
        w=np.where(fin,1/(zs-z0+0j*fin),0)
        w=w-w.mean(); sp=np.abs(w).max()
        dd=np.abs(w[:,None]-w[None,:])+np.eye(len(w))*9*sp
        sc=dd.min()/sp
        if best is None or sc>best[0]: best=(sc,z0)
    z0=best[1]
    w=np.where(fin,1/(zs-z0+0j*fin),0); w=w-w.mean(); w=w/np.abs(w).max()
    out=[(c,k,wz) for (c,k,_),wz in zip(pts,w)]
    return out
def choose_fix(pts):
    zs=np.array([p[2] for p in pts]); n=len(zs)
    best=max(itertools.combinations(range(n),3),key=lambda t:min(abs(zs[t[0]]-zs[t[1]]),abs(zs[t[0]]-zs[t[2]]),abs(zs[t[1]]-zs[t[2]])))
    return list(best)
# ---- the square system ----
class Sys:
    def __init__(s,pts):
        s.pts=pts; s.n=4*m+4
        # fixed: three points of fibre 0 (or first three); exact float constants
        s.fix=choose_fix(pts); s.free=[i for i in range(len(pts)) if i not in s.fix]
        s.lam_c=[1,2,3,4,5]   # lambda_0 = 1
    def unpack(s,x):   # x: D vector of length n
        P=[None]*len(s.pts)
        for i in s.fix: P[i]=D(s.pts[i][2],0.0)
        for j,i in enumerate(s.free): P[i]=x[j]
        lam={0:D(1.0,0.0)}
        for j,c in enumerate(s.lam_c): lam[c]=x[len(s.free)+j]
        return P,lam
    def polyprod(s,factors):   # factors: list of D scalars p, product of (y-p), ascending coeffs, as D vector
        co=D(np.array([1.0+0j]),0.0)
        for p in factors:
            n=co.c.size; new=D(np.zeros(n+1,complex),0.0)
            new[1:]=co; new[:n]=new[:n]-p*co
            co=new
        return co
    def factors(s,P,c,skip=None):
        f=[]; skipped=False
        for i,(cc,k,_) in enumerate(s.pts):
            if cc!=c: continue
            for t in range(k):
                if i==skip and not skipped: skipped=True; continue
                f.append(P[i])
        return f
    def F(s,x):
        P,lam=s.unpack(x)
        Pi={c:s.polyprod(s.factors(P,c)) for c in range(6)}
        out=[]
        for c in (2,3,4,5):
            v0,v1=Bh[c]
            out.append(lam[c]*Pi[c]-Pi[0]*v1-lam[1]*Pi[1]*v0)
        return D(np.concatenate([o.c for o in out]),np.concatenate([o.r for o in out]))
    def J(s,x):
        P,lam=s.unpack(x); N=s.n; mp=m+1
        Pi={c:s.polyprod(s.factors(P,c)) for c in range(6)}
        Jc=np.zeros((N,N),complex); Jr=np.zeros((N,N))
        def put(rowblock,col,v):
            Jc[rowblock*mp:(rowblock+1)*mp,col]=v.c; Jr[rowblock*mp:(rowblock+1)*mp,col]=v.r
        for j,i in enumerate(s.free):
            c,k,_=s.pts[i]
            q=s.polyprod(s.factors(P,c,skip=i)); q=D(np.concatenate([q.c,[0]]),np.concatenate([q.r,[0.0]])) if q.c.size<mp else q
            dq=q*(-float(k))          # d Pi_c / d p
            for b,cc in enumerate((2,3,4,5)):
                v0,v1=Bh[cc]
                if c==cc: put(b,j,lam[cc]*dq)
                elif c==0: put(b,j,dq*(-v1))
                elif c==1: put(b,j,lam[1]*dq*(-v0))
        for jj,c in enumerate(s.lam_c):
            col=len(s.free)+jj
            for b,cc in enumerate((2,3,4,5)):
                v0,v1=Bh[cc]
                if c==cc: put(b,col,Pi[cc])
                elif c==1: put(b,col,Pi[1]*(-v0))
        return D(Jc,Jr)
def initial(S):
    x=[S.pts[i][2] for i in S.free]
    # lambdas: from leading coeffs lam_c - v1 - v0*lam1 = 0 need lam1; get from P,Q later by least squares via Newton
    lam1=-1.0; x+= [lam1]+[Bh[c][1]+Bh[c][0]*lam1 for c in (2,3,4,5)]
    # reorder lam: lam_c list is [1,2,3,4,5]
    return np.array(x,complex)
def newton(S,x,it=40):
    for _ in range(it):
        f=S.F(D(x,0.0)).c; Jm=S.J(D(x,0.0)).c
        dx=np.linalg.lstsq(Jm,-f,rcond=None)[0]; x=x+dx
        if np.abs(dx).max()<1e-15*(1+np.abs(x).max()): break
    return x
def krawczyk(S,xt,rho):
    f=S.F(D(xt,0.0)); R=np.linalg.inv(S.J(D(xt,0.0)).c)
    X=D(xt,rho)
    JX=S.J(X)
    RJ=matvec_rad(R,JX)
    Mc=np.eye(S.n)-RJ.c; Mr=(RJ.r+u*np.abs(Mc))*SAFE
    Rf=matvec_rad(R,D(f.c[:,None],f.r[:,None])); Rf=D(Rf.c[:,0],Rf.r[:,0])
    n=S.n
    Krad=(np.abs(Rf.c)+Rf.r+((np.abs(Mc)+Mr)@rho)*(1+4*(n+4)*u))*SAFE
    return np.all(Krad<rho), (Krad/rho).max()
G=np.exp(1j*np.arange(12)*0.7)*(1+0.1*np.arange(12))
def keydisk(Pd,labs):
    n=len(labs); sub=np.array(list(itertools.combinations(range(n),4)))
    p=[Pd[sub[:,t]] for t in range(4)]
    l=((p[0]-p[2])*(p[1]-p[3]))/((p[0]-p[3])*(p[1]-p[2]))
    l2=l*l; num=l2-l+1.0; num=num*num*num; lm1=l-1.0; den=l2*(lm1*lm1)
    j=(num/den).absnorm()
    wts=np.prod(G[np.array(labs)[sub]],axis=1)
    return (j*wts).sum()
# ---- progression test ----
ks=list(range(3,4*m+2,2))
def has_perfect_matching(adj):   # adj: list of sets (rows k -> cols i)
    match={}
    def aug(k,seen):
        for i in adj[k]:
            if i in seen: continue
            seen.add(i)
            if i not in match or aug(match[i],seen): match[i]=k; return True
        return False
    return all(aug(k,set()) for k in range(len(adj)))
def prog_cert(Sd):
    n=Sd.shape[0]; assert n==2*m+4
    ch=[(a,b,c) for a in range(n) for b,c in itertools.combinations([i for i in range(n) if i!=a],2)]
    A=np.array([t[0] for t in ch]); Bi=np.array([t[1] for t in ch]); Ci=np.array([t[2] for t in ch])
    rest=np.array([[i for i in range(n) if i not in t] for t in ch])   # (nc, 2m+1)
    za,zb,zc=Sd[A],Sd[Bi],Sd[Ci]
    al=(zb+zc-za*2.0)*2.0/(zb-zc); be=(zb-za)*2.0-al*zb
    Z=Sd[rest]; za2=D(za.c[:,None],za.r[:,None]); al2=D(al.c[:,None],al.r[:,None]); be2=D(be.c[:,None],be.r[:,None])
    Y=(al2*Z+be2)/(Z-za2)          # (nc, 2m+1)
    nr=Y.shape[1]; inconcl=0; matched=0; maxmiss=0
    # Dickson recursion for all j at once
    c1=Y
    Dk=[D(np.full(c1.shape,2.0+0j),0.0),c1]
    for k in range(2,4*m+2): Dk.append(c1*Dk[-1]-Dk[-2])
    pred=stack([Dk[k] for k in ks],axis=2)   # (nc, nr, 2m)
    for j in range(nr):
        others=Y[:,[i for i in range(nr) if i!=j]]   # (nc, 2m)
        pj=D(pred.c[:,j,:,None],pred.r[:,j,:,None]); oj=D(others.c[:,None,:],others.r[:,None,:])
        inter=~disjoint(pj,oj)                   # (nc, k, i)
        empty=~inter.any(2)                      # some k with no candidate
        ok=empty.any(1)
        for t in np.where(~ok)[0]:
            adj=[set(np.where(inter[t,kk])[0].tolist()) for kk in range(len(ks))]
            if has_perfect_matching(adj): inconcl+=1
            else: matched+=1
    return len(ch)*nr, inconcl, matched
# ---- main loop ----
t0=time.time(); res={}; DUMP=[]
log=open(f'/tmp/gg2/fork_cert/certd{m}.log','w')
def pr(*a):
    s=' '.join(str(x) for x in a); print(s,flush=True); log.write(s+'\n'); log.flush()
pr('m',m,'rep tuples',len(d['covers']),'covers',sum(len(v) for v in d['covers'].values()),'hur',{k:hur[k] for k in d['covers']})
allok=True
for tt,lst in d['covers'].items():
    keys=[]; nok=0
    for idx,(P,Q,simple) in enumerate(lst):
        pts=normalize(config(P,Q,tt))
        S=Sys(pts); x=newton(S,initial(S))
        resid=np.abs(S.F(D(x,0.0)).c).max()
        ok=False
        for rr in (1e-10,1e-9,1e-11,1e-8,1e-12):
            rho=np.full(S.n,rr)
            ok,q=krawczyk(S,x,rho)
            if ok: break
        rec={'ok':ok,'resid':resid,'rho':rr,'q':q}
        if ok:
            X=D(x,rho); Pd,lam=S.unpack(X)
            Pd=stack(Pd); labs=[c if k==1 else 6+c for c,k,_ in pts]
            lamok=all(not np.any(np.abs(lam[c].c)<=lam[c].r) for c in lam)
            ii,jj=np.triu_indices(len(pts),1)
            distinct=bool(np.all(disjoint(Pd[ii],Pd[jj])))
            kd=keydisk(Pd,labs); keys.append(kd)
            simp=[i for i,(c,k,_) in enumerate(pts) if k==1]
            SPD=Pd[np.array(simp)]; DUMP.append((tt,idx,SPD.c.copy(),SPD.r.copy()))
            ntot,inc,mat=prog_cert(SPD)
            rec.update(lamok=lamok,distinct=distinct,prog_total=ntot,prog_inconcl=inc,prog_bymatching=mat,
                       sep=float(min(np.abs(Pd.c[ii]-Pd.c[jj]))),maxrad=float(Pd.r.max()))
            good=lamok and distinct and inc==0
        else: good=False; keys.append(None)
        nok+=good; allok&=good
        res[(tt,idx)]=rec
        if not good or idx%20==0: pr(tt,idx,rec,round(time.time()-t0,1))
    # distinctness within tuple
    kc=[k for k in keys if k is not None]
    pair_ok=True
    for a in range(len(kc)):
        for b in range(a):
            if not disjoint(kc[a],kc[b]): pair_ok=False; pr('KEY OVERLAP',tt,a,b)
    minrel=min((abs(kc[a].c-kc[b].c) for a in range(len(kc)) for b in range(a)),default=np.inf)
    maxkr=max(float(k.r) for k in kc)
    pr('TUPLE',tt,'certified',nok,'/',len(lst),'hur',hur[tt],'keys pairwise disjoint',pair_ok,'min key gap',minrel,'max key radius',maxkr)
    allok&=pair_ok and nok==hur[tt]
import disk as _dk
pr('ALL OK' if allok else 'NOT ALL OK','time',round(time.time()-t0,1),'max r/|c| in inv',_dk.MAXRATIO)
pickle.dump(res,open(f'/tmp/gg2/fork_cert/cert{m}.pkl','wb')); pickle.dump(DUMP,open(f'/tmp/gg2/fork_cert/simple{m}.pkl','wb'))
