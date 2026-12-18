# Independent re-implementation of the audited Lemma-R chain (C'' etc.), from the formulas (no project imports).
import math, sys
from kiteW import W as _W
from functools import lru_cache
@lru_cache(None)
def WK(x): return _W(x,20000)
pi=math.pi
L=math.acosh(1+math.sqrt(2)); SIG=math.sqrt(1+(pi/L)**2); c=1/SIG; r1=math.asinh(c)
Rc=math.acosh(1/(math.tan(pi/8)*math.tan(pi/3))); q0=math.cosh(L/2)-1
TAU=5.0; SEEDMAX=4.8969; RSEED=10.78; seedT=RSEED+L+2*math.log(1+math.exp(-RSEED))
def Kof(e):
    r=math.tanh(0.5); lam=2/(1-r*r); f=lam**2*(math.exp(2*e)-1)
    return (((2/r)*(e+r*r/4*f)+r*f)/2+e)/e
def consts(tau):
    x=math.exp(-tau); e=-0.5*math.log(1-4*x); return e/(2*x), Kof(e)-1+math.exp(e)
def I(Lp,d):
    u0=(Lp+d)/2
    if u0>=Lp: return 0.5*(Lp*math.exp(Lp)+(math.exp(Lp)-math.exp(-Lp))/2)
    p1=0.5*(u0*math.exp(Lp)+(math.exp(2*u0-Lp)-math.exp(-Lp))/2); v0=Lp-u0
    return p1+0.5*math.exp(d)*((math.exp(2*v0)-1)/2+v0)
def direct(T,Lp,d):
    tm=T-min((Lp+d)/2,Lp)-1
    if tm<TAU: return math.inf
    b,K1=consts(tm); return 2*b*K1*math.exp(1-T)*I(Lp,d)
def err(T,s,La,d):
    top=max(La,SEEDMAX); E=direct(T,top,0)
    if E>=L: return math.inf
    return direct(T,s,d)+2*math.asinh(math.sinh(E/2)*math.sinh(s)/math.sinh(top))
def sup(p,lo,hi,it=70):
    for _ in range(it):
        m=(lo+hi)/2; lo,hi=(m,hi) if p(m) else (lo,m)
    return lo
def Dinv(D): return 0.0 if D<=2*math.log(2) else 2*math.acosh(math.exp(D/2)/2)
def band(lo,hi):
    a2=(1/math.tanh(lo/2))**2*2*pi*(math.cosh(hi)-math.cosh(lo)) if lo>0 else math.inf
    return 2*pi*(math.cosh(hi)-math.cosh(lo))+3*min(2*pi*(math.cosh(hi)-1)+pi,a2)
def nv(s1,s2): return band(Dinv(s1-L/2) if s1>L/2 else 0.0, Dinv(s2+L/2))/(pi*q0)
def LF(T0): t=Dinv(T0); return 2*pi*math.sinh(t)*(1+3/math.tanh(t/2))
ROWS={"C''":(9,5.5,2/11,6/11),"K_near":(3,1.5,0.0,2/3),"C'":(11,49/6,2/7,26/49),"cone6":(7,5.5,6/11,6/11)}
DISK=(L/2,pi*q0); S=(1.2393,1.4755066988007923); DIA=(1.6,1.7859704209755831*1.0)
def bound(row="C''",eps0=0.13,starts=(S,),Cmode=None,T1=12.0,T2=30.0,h=0.005,startC=False,odeF=False,taus=(0.0,)):
    cst,tc,wC,wE=ROWS[row]; best=(math.inf,None); T=T1
    while T<T2:
        La=sup(lambda m: err(T,m,m,0)<L,0.0,T)
        rf=sup(lambda m: err(T,m+1,La,1)<eps0 and T-m-2>=TAU,0.0,T)
        ok=not(T<seedT or T-La/2-1<TAU or rf-Rc<r1 or rf+L>La or (La-L)/2<1 or err(T,(La-L)/2+1,La,1)>=eps0)
        if ok:
            T0=T-Rc; NL=nv(T0,T); cy=1.5/pi*(SIG*LF(T0)+pi*NL)
            fw=nv(0.0,L)+max(0.5,wE)*nv(L,T); fL=nv(T-L,T); Nlow=nv(0.0,T)
            if Cmode is None: sC=La-L-Rc; kC=1.0; fLt=0.5*fL
            else: t,e=Cmode; sC=La-t; kC=(2*pi/3)/e; fLt=(pi/3)/e*fL
            # forcing part of y: (3/2pi)(sigma*L_F*phi + pi*N_L), phi = 1 - e^{-c(s-s1)} with odeF (exact Gronwall), else 1
            sLF=SIG*LF(T0)
            def cyf(s,s1): return 1.5/pi*(sLF*((1-math.exp(-c*(s-s1))) if odeF else 1.0)+pi*NL)
            # |C| bound (disk start, as audited); with startC the start value also carries -pi*N_L
            EC=math.exp(-c*(sC-r1))
            Ca=kC*3*EC; Cb=kC*(cyf(sC,r1)-(1.5*NL*EC if startC else 0.0))+fLt
            cands=[(r1,(2*pi, -pi*NL if startC else 0.0))]
            for s1,u in starts:
                if rf-Rc<s1 or sC<s1: continue
                if startC:   # E(s1) <= 2pi a - u|P| - pi|C| - pi N_L,  |P| >= 2a+4-|C|-Nlow,  u<pi
                    assert u<pi
                    cands.append((s1,(2*pi-2*u, -u*(4-Nlow)-pi*NL)))
                else:
                    cands.append((s1,(2*pi-u*(2-Ca), -u*(4-Cb-Nlow))))
            for s1,(al,be) in cands:
                y1=(al*math.exp(-c*(rf-Rc-s1)), be*math.exp(-c*(rf-Rc-s1)))
                y2=(al*math.exp(-c*(sC-s1)), be*math.exp(-c*(sC-s1)))
                CA=kC*1.5/pi*y2[0]; CB=kC*(1.5/pi*y2[1]+cyf(sC,s1))+fLt
                for tau in taus:
                  # kite-distance refinement (sub-c2 Lemma W): y(rho_f) <= (3/2pi)(E(r)+pi N_L)/W + |C|(1/W-1),
                  # r = rho_f - Rc + tau, W = W(Rc - tau) (safety factor 0.9999); tau=0 is the audited form
                  Wt=1.0 if tau==0.0 else 0.9999*WK(Rc-tau)
                  r=rf-Rc+tau; Ef=math.exp(-c*(r-s1))
                  ya=1.5/pi*al*Ef/Wt; yb=(1.5/pi*be*Ef+cyf(r,s1))/Wt+(1/Wt-1)*CB
                  ya+=(1/Wt-1)*CA
                  A=ya+(1+wC)*CA; B=fw+yb+(1+wC)*CB
                  if tc*A<1:
                    a=(cst+tc*B)/(1-tc*A)
                    if a<best[0]: best=(a,(round(T,4),round(La,3),round(rf,3),round(tc*A,3),s1,tau))
                continue
                if tc*A<1:
                    a=(cst+tc*B)/(1-tc*A)
                    if a<best[0]: best=(a,(round(T,4),round(La,3),round(rf,3),round(tc*A,3)))
        T+=h
    return math.log10(best[0]),best[1]
