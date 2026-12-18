# independent re-implementation of the route-E chain (a+b+c) + FH/FD/Ct, from the formulas in combo.md / sub-fw.md
import math, sys
pi=math.pi
L=math.acosh(1+math.sqrt(2)); hL=L/2
Rc=math.atanh(math.tanh(hL)/math.cos(pi/8))
sig=math.hypot(1,pi/L); cdec=1/sig; r1=math.asinh(cdec)
q0=math.cosh(hL)-1
TAUS=5.0; SMAX=4.8969; RSEED=10.78; SEEDT=RSEED+L+2*math.log1p(math.exp(-RSEED))
E2=2.055543
# --- kite area a_s(r) (8 kites, smooth vertex), Gauss-Legendre in theta per piecewise
def _rho(th): return math.atanh(math.tanh(hL)/math.cos(th))
def a_s(r,N=40000):
    h=(pi/8)/N; s=0.0
    for i in range(N):
        th=(i+0.5)*h; s+=math.cosh(min(r,_rho(th)))-1
    return 16*s*h
_cache={}
def A_s(r):
    k=round(r,9)
    if k not in _cache: _cache[k]=a_s(r)
    return _cache[k]
def Wfrac(x): return min(1.0,A_s(x)*3/(2*pi))
# --- transport (Lemma R)
def Kc(e):
    r=math.tanh(0.5); lam=2/(1-r*r); f=lam*lam*(math.exp(2*e)-1)
    return (((2/r)*(e+r*r*f/4)+r*f)/2+e)/e
def bk(tm):
    x=math.exp(-tm); e=-0.5*math.log(1-4*x); return e/(2*x), Kc(e)-1+math.exp(e)
def Iint(Lp,d):
    u0=(Lp+d)/2
    if u0>=Lp: return 0.5*(Lp*math.exp(Lp)+math.sinh(Lp))
    v0=Lp-u0
    return 0.5*(u0*math.exp(Lp)+(math.exp(2*u0-Lp)-math.exp(-Lp))/2)+0.5*math.exp(d)*((math.exp(2*v0)-1)/2+v0)
def direct(T,Lp,d):
    tm=T-min((Lp+d)/2,Lp)-1
    if tm<TAUS: return math.inf
    b,K1=bk(tm); return 2*b*K1*math.exp(1-T)*Iint(Lp,d)
def err(T,s,La,d):
    top=max(La,SMAX); E=direct(T,top,0)
    if E>=L: return math.inf
    return direct(T,s,d)+2*math.asinh(math.sinh(E/2)*math.sinh(s)/math.sinh(top))
def sup(pred,lo,hi):
    for _ in range(80):
        m=(lo+hi)/2
        if pred(m): lo=m
        else: hi=m
    return lo
# --- depth / areas.  depth D_h = 2log(2cosh(delta/2)); type (3,1): 1 D_s (2pi), 3 D_c (B1 / B1')
def Dinv(D): return 0.0 if D<=2*math.log(2) else 2*math.acosh(math.exp(D/2)/2)
def band(lo,hi):
    ds=2*pi*(math.cosh(hi)-math.cosh(lo))
    full=2*pi*(math.cosh(hi)-1)+pi
    alt=(math.cosh(lo/2)/math.sinh(lo/2))**2*ds if lo>0 else math.inf
    return ds+3*min(full,alt)
def bandD(D1,D2): return band(Dinv(D1),Dinv(D2))
def nv(D1,D2): return band(Dinv(D1-hL) if D1>hL else 0.0, Dinv(D2+hL))/(pi*q0)
def LF(D): x=Dinv(D); return 2*pi*math.sinh(x)*(1+3*math.cosh(x/2)/math.sinh(x/2))
def nFH(T,r,Dsub=0.0,k=4,m1=3):
    y=Dinv(T+r); return (k*2*pi*(math.cosh(y)-1)+pi*m1-Dsub)/A_s(r)+m1/2
def eps0(rg,row):
    face=2*math.asinh(math.sin(pi/3)*math.sinh(rg-Rc)); lens=math.asinh(math.sin(pi/8)*math.sinh(rg)); edge=2*(rg-hL)
    e=0.999*min(face,lens,edge,0.57)
    if row=="K_near": e=min(e,0.999*0.27665)
    return e
ROWS={"C''":(9,5.5,2/11,6/11,1.2),"K_near":(3,1.5,0.0,2/3,1.02),"C'":(11,49/6,2/7,26/49,1.2),"cone6":(7,5.5,6/11,6/11,1.2)}
STARTS=((hL,pi*q0),(1.2393,1.4755066988007923),(1.6,1.7859704209755831))
def evalT(T,row,FH,FD,Ct,rfh,mul=None,wf_override=None):
    cst,tc,wC,wE,rg=ROWS[row]; e0=eps0(rg,row)
    La=sup(lambda m: err(T,m,m,0)<L,0.0,T)
    rf=sup(lambda m: err(T,m+rg,La,rg)<e0 and T-m-rg-1>=TAUS,0.0,T)
    if not (T>=SEEDT and T-La/2-1>=TAUS and rf-Rc>=r1 and rf+L<=La and (La-L)/2>=rg and err(T,(La-L)/2+rg,La,rg)<e0):
        return math.inf,None
    wf=max(0.5,wE)
    b1=bandD(T-Rc,T); Fc=LF(T)+8*pi; Ec=bandD(T-(2.0 if Ct else L+Rc),T); Ey=b1
    if FH:
        Nlow=nFH(T,hL); fw=(1-wf)*nv(0,L)+wf*nFH(T,rfh)
        fwD=0.0
        if FD:
            assert wf/A_s(rfh)<1.5/pi
            fwD=wf*b1/A_s(rfh)
    else:
        Nlow=nv(0,T); fw=nv(0,L)+wf*nv(L,T); fwD=0.0
    if mul:
        fw*=mul.get('fw',1); fwD*=mul.get('fw',1); Fc*=mul.get('LF',1); Ey*=mul.get('b1',1); Ec*=mul.get('b2',1); Nlow*=mul.get('Nlow',1)
    sC=La-2.0; best=(math.inf,None)
    cands=[(r1,2*pi,0.0)]+[(s1,2*pi-2*u,-u*(4-Nlow)) for s1,u in STARTS if s1<=rf-Rc and s1<=sC]
    for s1,al,be in cands:
        e2=math.exp(-cdec*(sC-s1)); ph=1-e2
        CA=al*e2/E2; CB=(be*e2+Fc*ph+Ec)/E2
        for k in range(9):
            tau=0.005*k
            if rf+tau>La: continue
            Wt=1.0 if k==0 else 0.9999*Wfrac(Rc-tau)
            r=rf-Rc+tau; ef=math.exp(-cdec*(r-s1)); ph2=1-ef
            ya=1.5/pi*al*ef/Wt+(1/Wt-1)*CA
            yb=1.5/pi*(be*ef+Fc*ph2+Ey)/Wt+(1/Wt-1)*CB
            A=ya+(1+wC)*CA; B=fw-fwD+yb+(1+wC)*CB
            if tc*A<1:
                a=(cst+tc*B)/(1-tc*A)
                if a<best[0]: best=(a,(round(T,4),round(La,3),round(rf,3),round(tc*A,3),s1,round(tau,3)))
    return best
def run(row,FH=False,FD=False,Ct=False,rfh=0.80,h=0.005,T1=12,T2=30,mul=None):
    best=(math.inf,None); n=int((T2-T1)/h)
    for i in range(n):
        T=T1+i*h; v=evalT(T,row,FH,FD,Ct,rfh,mul)
        if v[0]<best[0]: best=v
    # refine
    T0=best[1][0]
    for i in range(-60,61):
        T=T0+i*h/50; v=evalT(T,row,FH,FD,Ct,rfh,mul)
        if v[0]<best[0]: best=v
    return math.log10(best[0]),best[1]
if __name__=='__main__':
    rows=sys.argv[1:] or ["C''"]
    for row in rows:
        for lab,kw in (("base",{}),("FH(l/2)",dict(FH=True,rfh=hL)),("FH(.80)",dict(FH=True)),("FH+FD",dict(FH=True,FD=True)),("Ct",dict(Ct=True)),("FH+FD+Ct",dict(FH=True,FD=True,Ct=True))):
            v,i=run(row,**kw); print("%-7s %-9s %.4f %s"%(row,lab,v,i),flush=True)
