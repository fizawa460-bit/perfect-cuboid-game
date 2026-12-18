# Own re-implementation of the route-E C''/K_near/C'/cone6 chain with the good-disk radius rg and floor depth T0=T-D.
# Written from the formulas (E19 21.1-21.3, Lemma R, Lemma Y, Lemma C, starts S/DIA), not from chainRc's code structure.
import math, sys
pi=math.pi
ell=math.acosh(1+math.sqrt(2))
sig=math.sqrt(1+(pi/ell)**2); cdec=1/sig; r1=math.asinh(cdec)
RC=math.acosh(1/(math.tan(pi/8)*math.tan(pi/3)))
q0=math.cosh(ell/2)-1
TAUS=5.0; SEEDMAX=4.8969; RSEED=10.78
TSEED=RSEED+ell+2*math.log(1+math.exp(-RSEED))
def Kcoef(e):
    r=math.tanh(0.5); lam=2/(1-r*r); f=lam*lam*(math.exp(2*e)-1)
    grad=((2/r)*(e+r*r/4*f)+r*f)/2
    return grad/e+1.0
def beta_K1(tau):
    x=math.exp(-tau); e=-0.5*math.log(1-4*x)
    return e/(2*x), Kcoef(e)-1+math.exp(e)
def Iint(Lp,dd):
    u0=0.5*(Lp+dd)
    if u0>=Lp: return 0.5*(Lp*math.exp(Lp)+math.sinh(Lp))
    v0=Lp-u0
    return 0.5*(u0*math.exp(Lp)+0.5*(math.exp(2*u0-Lp)-math.exp(-Lp)))+0.5*math.exp(dd)*(0.5*(math.exp(2*v0)-1)+v0)
def Iquad(Lp,dd,n=20000):
    s=0.0; h=Lp/n
    for i in range(n+1):
        u=i*h; wgt=(1 if i in (0,n) else (4 if i%2 else 2))
        s+=wgt*math.exp(min(u,Lp-u+dd))*math.cosh(Lp-u)
    return s*h/3
def direct(T,Lp,dd):
    tmin=T-min(0.5*(Lp+dd),Lp)-1.0          # min depth of the 1-neighbourhood of the path (T2')
    if tmin<TAUS: return float('inf')
    b,K1=beta_K1(tmin); return 2*b*K1*math.exp(1-T)*Iint(Lp,dd)
def err(T,s,La,dd):
    top=max(La,SEEDMAX); Em=direct(T,top,0.0)
    if Em>=ell: return float('inf')
    return direct(T,s,dd)+2*math.asinh(math.sinh(Em/2)*math.sinh(s)/math.sinh(top))
def supbis(pred,lo,hi,n=80):
    if not pred(lo): return None
    for _ in range(n):
        m=0.5*(lo+hi)
        if pred(m): lo=m
        else: hi=m
    return lo
def Dinv(D): return 0.0 if D<=2*math.log(2) else 2*math.acosh(math.exp(D/2)/2)
def band(lo,hi):
    a2=(1/math.tanh(lo/2))**2*2*pi*(math.cosh(hi)-math.cosh(lo)) if lo>0 else float('inf')
    return 2*pi*(math.cosh(hi)-math.cosh(lo))+3*min(2*pi*(math.cosh(hi)-1)+pi,a2)
def nv(s1,s2): return band(Dinv(s1-ell/2) if s1>ell/2 else 0.0,Dinv(s2+ell/2))/(pi*q0)
def LF(T0):
    t=Dinv(T0); return 2*pi*math.sinh(t)*(1+3/math.tanh(t/2))
ROWS={"C''":(9,5.5,2/11,6/11),"K_near":(3,1.5,0.0,2/3),"C'":(11,49/6,2/7,26/49),"cone6":(7,5.5,6/11,6/11)}
S_START=(1.2393,1.4755066988007923); DIA=(1.6,1.7859704209755831); DISK=(ell/2,pi*q0)
def at_T(T,row,eps0,rg,D,starts,Ct):
    """returns (a, info) or None at depth threshold T"""
    cst,tc,wC,wE=ROWS[row]
    if T<TSEED: return None
    La=supbis(lambda m: err(T,m,m,0.0)<ell,0.0,T)
    if La is None or T-La/2-1<TAUS: return None
    rf=supbis(lambda m: err(T,m+rg,La,rg)<eps0 and T-m-rg-1>=TAUS,0.0,T)
    if rf is None: return None
    if rf-RC<r1 or rf+ell>La: return None
    rho=(La-ell)/2
    if rho<rg or err(T,rho+rg,La,rg)>=eps0: return None
    T0=T-D; NL=nv(T0,T); cy=1.5/pi*(sig*LF(T0)+pi*NL)
    fw=nv(0.0,ell)+max(0.5,wE)*nv(ell,T); fL=nv(T-ell,T); Nlow=nv(0.0,T)
    t,e=Ct; sC=La-t; kC=(2*pi/3)/e; fLt=(pi/3)/e*fL
    Ca=kC*3*math.exp(-cdec*(sC-r1)); Cb=kC*cy+fLt
    best=None
    cands=[(lambda s:(2*pi*math.exp(-cdec*(s-r1)),0.0))]
    for s1,u in starts:
        if rf-RC<s1 or sC<s1: continue
        cands.append(lambda s,s1=s1,u=u:((2*pi-u*(2-Ca))*math.exp(-cdec*(s-s1)),-u*(4-Cb-Nlow)*math.exp(-cdec*(s-s1))))
    for y in cands:
        y1=y(rf-RC); y2=y(sC)
        CA=kC*1.5/pi*y2[0]; CB=kC*(1.5/pi*y2[1]+cy)+fLt
        A=1.5/pi*y1[0]+(1+wC)*CA; B=fw+1.5/pi*y1[1]+cy+(1+wC)*CB
        if tc*A<1:
            a=(cst+tc*B)/(1-tc*A)
            if best is None or a<best[0]: best=(a,dict(T=T,La=La,rf=rf,tcA=tc*A))
    return best
def bound(row="C''",eps0=0.235,rg=1.0,D=None,starts=(S_START,DIA),Ct=(2.0,2.055543),T1=12.0,T2=30.0,h=0.005):
    D=RC if D is None else D; best=None; n=int(round((T2-T1)/h))
    for i in range(n):
        T=T1+i*h; r=at_T(T,row,eps0,rg,D,starts,Ct)
        if r and (best is None or r[0]<best[0]): best=r
    return math.log10(best[0]),best[1]
if __name__=="__main__":
    for Lp,dd in ((5,1.2),(9.1,1.2),(3,0),(2,4)): print("I check",Lp,dd,Iint(Lp,dd),Iquad(Lp,dd))
