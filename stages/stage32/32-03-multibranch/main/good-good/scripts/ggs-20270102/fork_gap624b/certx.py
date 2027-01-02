# High-precision (fixed point 2^-240) Newton + Krawczyk for the square system of fork_cert/cert.py, for chosen
# covers of spts{m}.pkl. Outputs tight enclosures of all special points (as double centre + radius).
import sys, pickle, math, numpy as np, time
sys.path.insert(0,'/tmp/gg2/fork_gap624'); sys.path.insert(0,'/tmp/gg2/fork_gap624b')
from fx import X, disjointX, ONE, P
m=int(sys.argv[1]); ids=[int(a) for a in sys.argv[2].split(',')]; RHO=float(sys.argv[3]) if len(sys.argv)>3 else 1e-40
SPTS=sys.argv[4] if len(sys.argv)>4 else f'/tmp/gg2/fork_gap624/spts{m}.pkl'
src=open('/tmp/gg2/fork_gap624/cert.py').read().split('# ---- main loop ----')[0]
sys.argv=['cert.py',str(m)]; g={}; exec(compile(src,'cert_part','exec'),g)
D=g['D']; Bh=g['Bh']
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
if __name__=='__main__':
    o=pickle.load(open(SPTS,'rb'))
    out={}
    for ci in ids:
        t0=time.time(); e=o[ci]
        pts=[(c,k,z) for c,k,z in zip(e['lab'],e['mult'],e['c'])]
        S=g['Sys'](pts); x=g['newton'](S,g['initial'](S))
        ok,q,xx,fm,cond,SX=certify(S,x,RHO)
        Pp,lam=SX.unpack([X(a.re,a.im,RHO) for a in xx])
        lamok=all(lam[c].absup()>0 and not (math.hypot(lam[c].re/ONE,lam[c].im/ONE)*(1-1e-14)<=lam[c].r) for c in lam)
        nP=len(Pp); dis=all(disjointX(Pp[a],Pp[b]) for a in range(nP) for b in range(a))
        # same cover as the rep certified before? new tight disks (as double disks) inside old 3e-11 box
        cd=[p.err_to_double() for p in Pp]
        # identity with the certified rep: old box B' = (old point disks, lambdas L(old point disks)) must lie in a
        # box of radius RB around the new centre on which Krawczyk proves uniqueness
        Pd_old=[D(e['c'][i],e['r'][i]) for i in range(len(pts))]
        ssum=lambda cc: sum((Pd_old[i]*float(pts[i][1]) for i in range(len(pts)) if pts[i][0]==cc), D(0.0,0.0))
        s0,s1,s2=ssum(0),ssum(1),ssum(2); lam1=(s2-s0)/(s1-s2)
        lamo=[lam1]+[lam1*Bh[cc][0]+Bh[cc][1] for cc in (2,3,4,5)]
        Bo=[Pd_old[i] for i in S.free]+lamo
        assert all(e['r'][i]==0 and pts[i][2]==e['c'][i] for i in S.fix)
        need=max(abs(a.c()-b.c)+float(b.r)+1e-60 for a,b in zip(xx,Bo))
        RB=max(need*2,1e-12)
        f=SX.F(xx); Jc=np.array([[ee.c() for ee in row] for row in SX.J(xx)]); R=Rx(np.linalg.inv(Jc))
        okB,qB=kraw(SX,xx,f,R,RB)
        inside=(okB,RB,qB)
        print('cover',ci,'krawczyk',ok,'q',q,'rho',RHO,'resid',fm,'cond',cond,'lam!=0',lamok,'disjoint',dis,'inside old box',inside,
              'maxr',max(r for _,r in cd),'t',round(time.time()-t0,1),flush=True)
        out[ci]=dict(ok=ok and lamok and dis and inside[0],c=np.array([z for z,_ in cd]),r=np.array([r for _,r in cd]),lab=e['lab'],mult=e['mult'],tt=e['tt'],idx=e['idx'],inside=inside,fix=S.fix,
                     x=[(a.re,a.im) for a in xx])
    pickle.dump(out,open('/tmp/gg2/fork_gap624b/tight%d_%s.pkl'%(m,sys.argv[2].replace(',','_') if False else 'x'),'wb'))
