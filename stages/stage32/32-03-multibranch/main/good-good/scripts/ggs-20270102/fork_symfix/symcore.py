# symcore.py: the square polynomial system of the degree-m covers (verbatim from fork_gap624/cert.py, the
# version used by every certification run since fork_cert) and its fixed-point (2^-240) multiprecision version
# (verbatim from fork_gap624b/certx.py). Set symcore.m before use.
import itertools, math, numpy as np
from disk import D, disjoint, stack, matvec_rad, u, SAFE
from fx import X, disjointX, ONE, P
m=None
Bh=[(0,1),(1,0),(1,1),(-1,1),(1j,1),(-1j,1)]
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

# ---- multiprecision version (certx.py) ----
def BX(v):   # exact small Gaussian integers
    return v
def polyprod(fs):
    co=[X(ONE,0,0.0)]
    for p in fs:
        new=[None]*(len(co)+1)
        for i in range(len(co)+1):
            t=None
            if i>=1: t=co[i-1]
            if i<len(co):
                s=-(p*co[i]); t=s if t is None else t+s
            new[i]=t
        co=new
    return co
def scal(a,v):   # multiply disk by exact Gaussian integer v in {0,±1,±i}
    v=complex(v)
    if v==0: return X(0,0,0.0)
    if v==1: return a
    if v==-1: return -a
    if v==1j: return a.mulj()
    if v==-1j: return -(a.mulj())
    raise
class SysX:
    def __init__(s,S):
        s.S=S; s.pts=S.pts; s.n=S.n; s.fix=S.fix; s.free=S.free
        s.fixX={i:X.of(S.pts[i][2]) for i in S.fix}
        for i in S.fix: s.fixX[i].r=0.0   # fixed values are exact binary numbers, exact in fixed point (P large)
    def unpack(s,x):
        Pp=[None]*len(s.pts)
        for i in s.fix: Pp[i]=s.fixX[i]
        for j,i in enumerate(s.free): Pp[i]=x[j]
        lam={0:X(ONE,0,0.0)}
        for j,c in enumerate([1,2,3,4,5]): lam[c]=x[len(s.free)+j]
        return Pp,lam
    def factors(s,Pp,c,skip=None):
        f=[]; sk=False
        for i,(cc,k,_) in enumerate(s.pts):
            if cc!=c: continue
            for t in range(k):
                if i==skip and not sk: sk=True; continue
                f.append(Pp[i])
        return f
    def F(s,x):
        Pp,lam=s.unpack(x); Pi={c:polyprod(s.factors(Pp,c)) for c in range(6)}
        out=[]
        for c in (2,3,4,5):
            v0,v1=Bh[c]
            for t in range(m+1):
                e=lam[c]*Pi[c][t]-scal(Pi[0][t],v1)-scal(lam[1]*Pi[1][t],v0)
                out.append(e)
        return out
    def J(s,x):
        Pp,lam=s.unpack(x); N=s.n; mp=m+1
        Pi={c:polyprod(s.factors(Pp,c)) for c in range(6)}
        Z=X(0,0,0.0); Jm=[[Z]*N for _ in range(N)]
        for j,i in enumerate(s.free):
            c,k,_=s.pts[i]
            q=polyprod(s.factors(Pp,c,skip=i))
            while len(q)<mp: q.append(Z)
            dq=[qq*(-k) for qq in q]
            for b,cc in enumerate((2,3,4,5)):
                v0,v1=Bh[cc]
                for t in range(mp):
                    if c==cc: Jm[b*mp+t][j]=lam[cc]*dq[t]
                    elif c==0: Jm[b*mp+t][j]=scal(dq[t],-v1)
                    elif c==1: Jm[b*mp+t][j]=scal(lam[1]*dq[t],-v0)
        for jj,c in enumerate([1,2,3,4,5]):
            col=len(s.free)+jj
            for b,cc in enumerate((2,3,4,5)):
                v0,v1=Bh[cc]
                for t in range(mp):
                    if c==cc: Jm[b*mp+t][col]=Pi[cc][t]
                    elif c==1: Jm[b*mp+t][col]=scal(Pi[1][t],-v0)
        return Jm
def Rx(Rd):   # exact fixed-point copy of a double matrix (the approximate inverse; any matrix is allowed)
    return [[X(int(round(v.real*ONE)),int(round(v.imag*ONE)),0.0) for v in row] for row in Rd]
def matvec(R,v):
    out=[]
    for row in R:
        acc=X(0,0,0.0)
        for a,b in zip(row,v): acc=acc+a*b
        out.append(acc)
    return out
def certify(S,x0,rho,log=print):
    SX=SysX(S); n=S.n
    x=[X.of(z) for z in x0]
    for xx in x: xx.r=0.0
    for it in range(12):
        f=SX.F(x)
        fm=max(abs(e.c()) for e in f)
        Jc=np.array([[e.c() for e in row] for row in SX.J(x)])
        Rd=np.linalg.inv(Jc); R=Rx(Rd)
        dx=matvec(R,f)
        x=[X(a.re-d.re,a.im-d.im,0.0) for a,d in zip(x,dx)]
        if fm<1e-60: break
    f=SX.F(x); fm=max(abs(e.c()) for e in f)
    Jc=np.array([[e.c() for e in row] for row in SX.J(x)]); Rd=np.linalg.inv(Jc); R=Rx(Rd)
    cond=np.linalg.cond(Jc)
    return kraw(SX,x,f,R,rho)+(x,fm,cond,SX)
def kraw(SX,x,f,R,rho):
    n=SX.n
    Xb=[X(a.re,a.im,rho) for a in x]
    JX=SX.J(Xb)
    Rf=matvec(R,f)
    # M = I - R J(X)
    Krad=[]
    for i in range(n):
        s=Rf[i].absup()
        for j in range(n):
            acc=X(ONE if i==j else 0,0,0.0)
            for k in range(n): acc=acc-R[i][k]*JX[k][j]
            s+=acc.absup()*rho
        Krad.append(s*(1+1e-12))
    q=max(Krad)/rho
    return q<1, q
