# Independent re-implementation of the audited Lemma-R chain (C'' etc.), from the formulas (no project imports).
import math, sys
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
def bound(row="C''",eps0=0.13,starts=(S,),Cmode=None,T1=12.0,T2=30.0,h=0.005,floor='old',detail=False,mul=None):
    mul=mul or {}
    cst,tc,wC,wE=ROWS[row]; best=(math.inf,None,None); T=T1
    while T<T2:
        La=sup(lambda m: err(T,m,m,0)<L,0.0,T)
        rf=sup(lambda m: err(T,m+1,La,1)<eps0 and T-m-2>=TAU,0.0,T)
        ok=not(T<seedT or T-La/2-1<TAU or rf-Rc<r1 or rf+L>La or (La-L)/2<1 or err(T,(La-L)/2+1,La,1)>=eps0)
        if ok:
            T0=T-Rc; NL=nv(T0,T)
            if floor=='old': cy=1.5/pi*(SIG*LF(T0)+pi*NL)
            elif floor=='T':   # Lemma F (floor at T): U^T_s={D_h>=T, d_P>=s}, n(U^T_s)=|C|; lost cell area <= band [T-Rc,T)
                cy=1.5/pi*(SIG*LF(T)+band(Dinv(T-Rc),Dinv(T)))
            elif floor=='T2':  # + Lemma F2: floor neighbours of c also give shares; all lost kite area in band [T-l-Rc,T)
                cy=1.5/pi*(SIG*LF(T)+band(Dinv(T-Rc),Dinv(T)))
            elif floor=='T3':  # + Lemma G: floor boundary enters with coefficient 1 (not sigma), extra constant 8pi
                cy=1.5/pi*(mul.get('LF',1)*LF(T)+8*pi+mul.get('b1',1)*band(Dinv(T-Rc),Dinv(T)))
            else: raise ValueError(floor)
            cyC=cy
            fw=mul.get('fw',1)*(nv(0.0,L)+max(0.5,wE)*nv(L,T)); fL=nv(T-L,T); Nlow=mul.get('Nlow',1)*nv(0.0,T)
            if Cmode is None: sC=La-L-Rc; kC=1.0; fLt=0.5*fL
            else: t,e=Cmode; sC=La-t; kC=(2*pi/3)/e; fLt=(pi/3)/e*fL
            if floor=='T2' and Cmode is not None:
                cyC=1.5/pi*(SIG*LF(T)+band(Dinv(T-L-Rc),Dinv(T))); fLt=0.0
            if floor=='T3' and Cmode is not None:
                cyC=1.5/pi*(mul.get('LF',1)*LF(T)+8*pi+mul.get('b2',1)*band(Dinv(T-L-Rc),Dinv(T))); fLt=0.0
            Ca=kC*3*math.exp(-c*(sC-r1)); Cb=kC*cyC+fLt
            cands=[lambda s:(2*pi*math.exp(-c*(s-r1)),0.0)]
            for s1,u in starts:
                if rf-Rc<s1 or sC<s1: continue
                cands.append(lambda s,s1=s1,u=u:((2*pi-u*(2-Ca))*math.exp(-c*(s-s1)),-u*(4-Cb-Nlow)*math.exp(-c*(s-s1))))
            for ad in cands:
                y1=ad(rf-Rc); y2=ad(sC)
                CA=kC*1.5/pi*y2[0]; CB=kC*(1.5/pi*y2[1]+cyC)+fLt
                A=1.5/pi*y1[0]+(1+wC)*CA; B=fw+1.5/pi*y1[1]+cy+(1+wC)*CB
                if tc*A<1:
                    a=(cst+tc*B)/(1-tc*A)
                    if a<best[0]: best=(a,(round(T,4),round(La,3),round(rf,3),round(tc*A,3)),dict(T=T,A=A,B=B,cy=cy,fw=fw,fL=fL,NL=NL,Nlow=Nlow,CA=CA,CB=CB,y1=y1))
        T+=h
    if detail: return math.log10(best[0]),best[1],best[2]
    return math.log10(best[0]),best[1]
