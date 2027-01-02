"""1本の脚 (x, an, n, prof) -> 4倍精度の Newton と奇数の点 -> 4倍精度の周期 -> E'' の格子（飽和した核、HNF）"""
import sys,os,numpy as np,pickle
WK='/tmp/g2/wk/speedup-20261118'; sys.path.insert(0,WK)
_a=list(sys.argv); sys.argv=['x','0','0','1']
import mono
from mono import System, homB
import seed as _seed
sys.argv=_a
sys.path.insert(0,'/tmp/fill'); from qwrap import qrun
exec(open('/tmp/fill/qjudge.py').read().replace("if __name__=='__main__':","if False:"))
PAIRS=[(0,1),(2,3),(4,5)]
FIXED3=np.array([0.31+0.17j,-0.52+0.44j,0.13-0.61j])
_S={}
def sysfor(n,prof):
    k=(n,tuple(prof))
    if k not in _S:
        rng=np.random.default_rng(7); L=rng.normal(size=2*(n+1))+1j*rng.normal(size=2*(n+1))
        _S[k]=System(n,tuple(prof),FIXED3,L)
    return _S[k]
def frame(p):
    Mt=np.array([[p[0],p[1]],[1,1]],complex); lm=np.linalg.solve(Mt,np.array([p[2],1])); return Mt*lm
def to_u(S,n,x2,an2,rng):
    B0=homB(); crit=[z for y in range(6) for z in an2[y][1]]; ysl=[y for y in range(6) for z in an2[y][1]]
    crit=np.array(crit,complex); ysl=np.array(ysl); groups=[[k for k in range(len(crit)) if ysl[k]==y] for y in range(6)]
    best=None
    for trial in range(40):
        idx=[];used=set()
        for y in S.ys:
            cand=[k for k in groups[y] if k not in used]; k=cand[0] if trial==0 else cand[rng.integers(len(cand))]; used.add(k); idx.append(k)
        cs=crit[idx]
        try: T=frame(cs[:3])@np.linalg.inv(frame(S.fixed)); Ti=np.linalg.inv(T)
        except np.linalg.LinAlgError: continue
        cnew=(Ti[0,0]*cs+Ti[0,1])/(Ti[1,0]*cs+Ti[1,1]); Dm=np.abs(cnew[:,None]-cnew[None]); np.fill_diagonal(Dm,np.inf)
        sc=max(1,np.abs(cnew).max())/Dm.min()
        if best is None or sc<best[0]: best=(sc,T,cnew)
    sc,T,cnew=best; p,q=x2[:n+1],x2[n+1:]
    P2,Q2=_seed.moebius_poly(p,T,n),_seed.moebius_poly(q,T,n); xx=np.concatenate([P2,Q2]); xx=xx/(xx@S.L)
    u=np.concatenate([xx,cnew[3:]])
    for _ in range(8):
        F,J,_=S.FJ(u[None],B0[None])
        try: u=u-np.linalg.solve(J[0],F[0])
        except np.linalg.LinAlgError: break
    return u
def alpha_pair(prof):
    for pr in PAIRS:
        if prof[pr[0]]+prof[pr[1]]==1: return pr
def judge_leg(x,an,n,prof,rng=np.random.default_rng(1),uq=None,odd=None):
    S=sysfor(n,prof); ys=list(S.ys); pr=alpha_pair(prof); others=[y for y in range(6) if y not in pr]
    ya=pr[0] if prof[pr[0]] else pr[1]; KD=[k for k in range(len(ys)) if ys[k]==ya][0]
    if uq is None:
        u=to_u(S,n,np.array(x,complex),an,rng)
        r=qrun(S,ys,[u],[homB()],n=n)[0]
        if not r[0]: return None
        uq,odd=r[3],r[4]
    if any(odd[y][1] for y in others): return None
    zs=[s for y in others for s in odd[y][0]]
    if len(zs)!=6: return None
    ds=('%.17e'%S.fixed[KD].real,'%.17e'%S.fixed[KD].imag) if KD<3 else uq[2*n+2+KD-3]
    Wd=np.array([complex(float(a),float(b)) for a,b in zs]); Wd=(Wd-complex(0.3137,0.2718))/(Wd-complex(-0.5772,1.4142))
    mu=np.mean(Wd); rr=max(abs(Wd-mu)); out=[]
    for m0 in [wlstar.base(Wd)[1], mu+2j*rr, mu-2*rr, mu+2*rr, mu-2j*rr]:
        try: W,R=run(zs,ds,m0,'1e-24'); out.append(judge_R2(R))
        except Exception: out.append(None)
    mins=min(abs(Wd[j]-Wd[k]) for j in range(6) for k in range(j+1,6))
    return out,mins
def canon_tau(t):
    if abs(abs(t.real)-0.5)<1e-9: t=complex(0.5,t.imag)
    if abs(abs(t)-1)<1e-9: t=complex(abs(t.real),t.imag)
    return t
def cm_dist(t,fmax):
    """min distance from reduced t to a reduced CM point (-b+2fi)/(2a) of disc -4f^2, f<=fmax"""
    best=(np.inf,None); amax=int(2*fmax/np.sqrt(3))+1
    for a in range(1,amax+1):
        f=round(a*t.imag); b=-round(2*a*t.real)
        if f<1 or f>fmax: continue
        if (b*b+4*f*f)%(4*a)!=0: continue
        c=(b*b+4*f*f)//(4*a)
        if not (abs(b)<=a<=c): continue
        tc=complex(-b/(2*a),f/a); d=abs(t-tc)
        if d<best[0]: best=(d,(a,b,c,f))
    return best

def moebius_poly_ld(co,T,n):
    a_,b_,c_,d_=T[0,0],T[0,1],T[1,0],T[1,1]; out=np.zeros(n+1,np.clongdouble)
    for k in range(n+1):
        term=np.array([1+0j],np.clongdouble)
        for _ in range(k): term=np.convolve(term,np.array([b_,a_],np.clongdouble))
        for _ in range(n-k): term=np.convolve(term,np.array([d_,c_],np.clongdouble))
        out+=co[k]*term
    return out
def fmtld(z): return np.format_float_scientific(np.longdouble(z.real),precision=21)+' '+np.format_float_scientific(np.longdouble(z.imag),precision=21)
def to_u_ld(S,n,a_,b_,crit,ysl,rng):
    """long double Moebius normalisation of refined (a_,b_,crit); returns u as list of string pairs for qtrack"""
    crit=np.array(crit,np.clongdouble); ysl=np.array(ysl); groups=[[k for k in range(len(crit)) if ysl[k]==y] for y in range(6)]
    best=None
    for trial in range(40):
        idx=[];used=set()
        for y in S.ys:
            cand=[k for k in groups[y] if k not in used]; k=cand[0] if trial==0 else cand[rng.integers(len(cand))]; used.add(k); idx.append(k)
        cs=crit[idx]; csd=cs.astype(complex)
        try: T=frame(csd[:3])@np.linalg.inv(frame(S.fixed)); Ti=np.linalg.inv(T)
        except np.linalg.LinAlgError: continue
        cnew=(Ti[0,0]*csd+Ti[0,1])/(Ti[1,0]*csd+Ti[1,1]); Dm=np.abs(cnew[:,None]-cnew[None]); np.fill_diagonal(Dm,np.inf)
        sc=max(1,np.abs(cnew).max())/Dm.min()
        if best is None or sc<best[0]: best=(sc,idx)
    idx=best[1]; cs=crit[idx]
    # exact Moebius in long double: T maps fixed (double constants) to cs[:3]
    def frame_ld(p):
        p=np.array(p,np.clongdouble); M=np.array([[p[0],p[1]],[1,1]],np.clongdouble)
        det=M[0,0]*M[1,1]-M[0,1]*M[1,0]; lm0=(M[1,1]*p[2]-M[0,1]*1)/det; lm1=(-M[1,0]*p[2]+M[0,0]*1)/det
        return np.array([[M[0,0]*lm0,M[0,1]*lm1],[M[1,0]*lm0,M[1,1]*lm1]],np.clongdouble)
    def inv2(A):
        det=A[0,0]*A[1,1]-A[0,1]*A[1,0]; return np.array([[A[1,1],-A[0,1]],[-A[1,0],A[0,0]]],np.clongdouble)/det
    Fc=frame_ld(cs[:3]); Ff=frame_ld(np.array(S.fixed,np.clongdouble)); T=Fc@inv2(Ff); Ti=inv2(T)
    cnew=(Ti[0,0]*cs+Ti[0,1])/(Ti[1,0]*cs+Ti[1,1])
    P2=moebius_poly_ld(np.array(a_,np.clongdouble),T,n); Q2=moebius_poly_ld(np.array(b_,np.clongdouble),T,n)
    xx=np.concatenate([P2,Q2]); Lld=np.array(S.L,np.clongdouble); xx=xx/(xx@Lld)
    u=np.concatenate([xx,cnew[3:]])
    return [fmtld(z) for z in u], u.astype(complex)
