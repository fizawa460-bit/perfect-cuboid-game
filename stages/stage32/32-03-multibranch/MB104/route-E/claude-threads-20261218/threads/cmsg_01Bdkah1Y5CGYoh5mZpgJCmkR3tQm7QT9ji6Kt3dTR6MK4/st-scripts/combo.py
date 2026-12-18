# combo.py -- one combined route-E chain (rewritten from the formulas of the audited chain, Cterm-scripts/audit/chain.py)
# with switchable options:
#   (a) sub-NL : floor in {'Y' (Lemma Y, floor T0=T-D), 'F' (Lemma F, floor T), 'F2' (+F2), 'FG' (+F2 +G-floor)}
#   (b) sub-Rc : rg (good-disk radius, eps0 from Lemma G-disk), D>Rc (Lemma Y', only with floor 'Y')
#   (c) sub-c2 : Y0 (keep -pi|C| [-pi N_L] at the start), ode (exact Groenwall), W (kite distance, tau grid)
# No project imports.  Only python3 stdlib.
# st-scripts copy (sub-st): adds a knob dict KN for the sensitivity breakdown and the option ND (no-defect form).
KN={}
def kn(k,d): return KN.get(k,d)
import math
pi=math.pi
ELL=math.acosh(1+math.sqrt(2))                 # edge of the pi/4 equilateral triangle
SIG=math.sqrt(1+(pi/ELL)**2); c=1/SIG          # P'' constant and decay rate
r1=math.asinh(c)
Rc=math.acosh(1/(math.tan(pi/8)*math.tan(pi/3)))  # circumradius
q0=math.cosh(ELL/2)-1
TAU=5.0; SEEDMAX=4.8969; RSEED=10.78
seedT=RSEED+ELL+2*math.log(1+math.exp(-RSEED))
E2=2.055543                                    # Lemma C, e(2.00) (audited, conservative)
TC=2.0
TND=TAU   # no-defect threshold in  T-rho_f-r_g-1 >= TND ; Lemma ND (sub-st): TND = 2 log 2 suffices
# ---------------- transport / error (Lemma R) ----------------
def _K(e):
    r=math.tanh(0.5); lam=2/(1-r*r); f=lam*lam*(math.exp(2*e)-1)
    return (((2/r)*(e+r*r*f/4)+r*f)/2+e)/e
# ---- Lemma K* (sub-st): sharp interior gradient for Delta_h w = e^{2w}-1 on the unit ball, |w|<=eps:
#   |grad_h w(z)| <= G1*eps + G2*(e^{2eps}-1-2eps),  G1 = 4/(pi sinh 1)  (l=1 kernel of Delta_h - 2: f_1 = sinh rho),
#   G2 = (J/2)(1+2 psi_max),  J = sinh1+1-(sinh1-1)/tanh(1/2)^2,  psi_max = (1-1/cosh1)/2.
# Translation part uses the depth AT the path point (>= tau(u)+1): |e^w-1| <= e^{eps*} * eps_b * e^{-1}.
_r=math.tanh(0.5)
G1=4/(pi*math.sinh(1.0))
JJ=math.sinh(1.0)+1-(math.sinh(1.0)-1)/_r**2
G2=(JJ/2)*(1+(1-1/math.cosh(1.0)))
KMODE='old'          # 'old' (E19 K, audited) | 'sharp' (Lemma K*) | 'sharpnoe' (Lemma K* without the e^{-1} point-depth trick)
def K1_sharp(e,pt=True):
    g=G1+G2*(math.exp(2*e)-1-2*e)/e
    return g+(math.exp(e-1) if pt else math.exp(e))
# Lemma K*_R: same with the ball B(z,R):  |grad_h w(z)| <= (4/(pi sinh R)) eps_R + G2(R) (e^{2eps_R}-1-2eps_R),
#   G2(R) = (J_R/2)(1+(1-1/cosh R)),  J_R = sinh R + R - (sinh R - R)/tanh(R/2)^2 ;  eps_R taken at depth tau(u)+1-R.
KR=1.0
def G2R(R): JR=math.sinh(R)+R-(math.sinh(R)-R)/math.tanh(R/2)**2; return (JR/2)*(1+(1-1/math.cosh(R)))
def _bk(tm):
    x=math.exp(-tm); e=-0.5*math.log(1-4*x); b=e/(2*x)
    if KMODE=='old': return b, _K(e)-1+math.exp(e)
    if KMODE=='sharpR':
        tR=tm+1-KR
        if tR<TAU: return b, math.inf
        xR=math.exp(-tR); eR=-0.5*math.log(1-4*xR); bR=eR/(2*xR)
        g=4/(pi*math.sinh(KR))+G2R(KR)*(math.exp(2*eR)-1-2*eR)/eR
        return b, math.exp(KR-1)*(bR/b)*g+math.exp(e-1)
    return b, K1_sharp(e, KMODE=='sharp')
def _I(Lp,d):
    u0=(Lp+d)/2
    if u0>=Lp: return 0.5*(Lp*math.exp(Lp)+math.sinh(Lp))
    v0=Lp-u0
    return 0.5*(u0*math.exp(Lp)+(math.exp(2*u0-Lp)-math.exp(-Lp))/2)+0.5*math.exp(d)*((math.exp(2*v0)-1)/2+v0)
def _direct(T,Lp,d):
    tm=T-min((Lp+d)/2,Lp)-1
    if tm<TAU: return math.inf
    b,K1=_bk(tm); return 2*b*K1*math.exp(1-T)*_I(Lp,d)
def err(T,s,La,d):
    top=max(La,SEEDMAX); E=_direct(T,top,0)
    if E>=ELL: return math.inf
    return _direct(T,s,d)+2*math.asinh(math.sinh(E/2)*math.sinh(s)/math.sinh(top))
def supb(pred,lo,hi,it=70):
    for _ in range(it):
        m=0.5*(lo+hi)
        if pred(m): lo=m
        else: hi=m
    return lo
# ---------------- counting helpers ----------------
def Dinv(D): return 0.0 if D<=2*math.log(2) else 2*math.acosh(math.exp(D/2)/2)
def band(lo,hi):        # area of {lo <= depth-radius < hi} (upper bound), radii in H^2 units
    alt=(1/math.tanh(lo/2))**2*2*pi*(math.cosh(hi)-math.cosh(lo)) if lo>0 else math.inf
    return 2*pi*(math.cosh(hi)-math.cosh(lo))+3*min(2*pi*(math.cosh(hi)-1)+pi,alt)
def nv(D1,D2): return band(Dinv(D1-ELL/2) if D1>ELL/2 else 0.0, Dinv(D2+ELL/2))/(pi*q0)
def LF(D): x=Dinv(D); return 2*pi*math.sinh(x)*(1+3/math.tanh(x/2))
def bandD(D1,D2): return band(Dinv(D1),Dinv(D2))
# ---------------- kite W (closed form, own derivation) ----------------
_t=math.tanh(ELL/2); _q=math.sqrt(1-_t*_t)
def W(x):
    if x>=Rc: return 1.0
    if x<=ELL/2: return (math.cosh(x)-1)*3
    thx=math.acos(_t/math.tanh(x))
    return ((math.asin(math.sin(thx)/_q)-thx)+(math.cosh(x)-1)*(pi/8-thx))/(pi/24)
# ---------------- Lemma G-disk: eps0(rg) ----------------
def eps0_of(rg,row):
    if rg is None: e=0.235                     # audited (C0 binds at 0.2357)
    else:
        face=2*math.asinh(math.sin(pi/3)*math.sinh(rg-Rc))
        lens=math.asinh(math.sin(pi/8)*math.sinh(rg))
        edge=2*(rg-ELL/2)
        e=0.999*min(face,lens,edge,0.57)
    if row=="K_near": e=min(e,0.999*0.27665)   # N3 (S^(4)) cap, K_near row only
    return e
ROWS={"C''":(9,5.5,2/11,6/11),"K_near":(3,1.5,0.0,2/3),"C'":(11,49/6,2/7,26/49),"cone6":(7,5.5,6/11,6/11)}
DISK=(ELL/2,pi*q0); S=(1.2393,1.4755066988007923); DIA=(1.6,1.7859704209755831)
STARTS=(DISK,S,DIA)
TAUS=tuple(0.005*k for k in range(0,9))
def bound(row="C''",floor='Y',D=None,rg=None,Y0=False,Y0N=True,ode=False,Wk=False,T1=12.0,T2=30.0,h=0.005,starts=STARTS,info=False):
    cst,tc,wC,wE=ROWS[row]
    cst=kn('cst',cst); tc=kn('tc',tc); wC=kn('wC',wC); wE=kn('wE',wE)
    rgv=1.0 if rg is None else rg
    eps0=kn('eps0',eps0_of(rg,row))
    Dfl=Rc if D is None else D
    assert floor=='Y' or D is None, "Y' (free T0) only applies to the T0-floor"
    assert Dfl>=Rc
    taus=TAUS if Wk else (0.0,)
    best=(math.inf,None); T=T1
    while T<T2:
        La=supb(lambda m: kn('errLa',1.0)*err(T,m,m,0)<ELL,0.0,T)+kn('dLa',0.0)
        tnd=kn('tau_nd',TND)
        rf=supb(lambda m: kn('errrf',1.0)*err(T,m+rgv,La,rgv)<eps0 and T-m-rgv-1>=tnd,0.0,T)+kn('drf',0.0)
        ok=(T>=seedT and T-La/2-1>=TAU and rf-Rc>=r1 and rf+ELL<=La and (La-ELL)/2>=rgv
            and err(T,(La-ELL)/2+rgv,La,rgv)<eps0)
        if ok:
            fw=kn('fw',1.0)*(nv(0.0,ELL)+max(0.5,wE)*nv(ELL,T)); fL=nv(T-ELL,T); Nlow=kn('Nlow',1.0)*nv(0.0,T)
            sC=La-TC; kC=kn('kC',1.0)*(2*pi/3)/kn('E2',E2)
            # ---- floor model: Ehat(s) = A(U_s) - pi|C| - pi*NL ; forcing Fc ; extras Ey (y) / Ec (|C|) ; fLt
            if floor=='Y':
                T0=T-Dfl
                if math.sinh(Dinv(T0))<c: T+=h; continue      # Y' lower limit pi sinh(Dinv T0) >= pi/sigma
                NL=nv(T0,T); Fc=SIG*LF(T0); Ey=pi*NL; Ec=pi*NL; fLt=(pi/3)/E2*fL
            else:
                NL=0.0; b1=bandD(T-Rc,T)
                Fc=kn('Fc',1.0)*((LF(T)+8*pi) if floor=='FG' else SIG*LF(T))
                Ey=kn('b1',1.0)*b1
                if floor in('F2','FG'): Ec=kn('b2',1.0)*bandD(T-ELL-Rc,T); fLt=0.0
                else: Ec=b1; fLt=(pi/3)/E2*fL
            def phi(s,s1): return (1-math.exp(-c*(s-s1))) if ode else 1.0
            # ---- |C| from the disk start at r1 (used by non-Y0 starts)
            EC=math.exp(-c*(sC-r1))
            NLs=NL if (Y0 and Y0N) else 0.0      # Y0N=False: drop the -pi*N_L part of Y0 (keep only -pi|C|)
            beta_d=-pi*NLs
            Ca=kC*1.5/pi*2*pi*EC; Cb=kC*1.5/pi*(beta_d*EC+Fc*phi(sC,r1)+Ec)+fLt
            cands=[(r1,2*pi,beta_d)]
            for s1,u in starts:
                if rf-Rc<s1 or sC<s1: continue
                assert u<pi
                if Y0: cands.append((s1,kn('alpha',1.0)*(2*pi-2*u),-u*(4-Nlow)-pi*NLs))
                else:  cands.append((s1,2*pi-u*(2-Ca),-u*(4-Cb-Nlow)))
            for s1,al,be in cands:
                e2=math.exp(-c*(sC-s1))
                CA=kC*1.5/pi*al*e2; CB=kC*1.5/pi*(be*e2+Fc*phi(sC,s1)+Ec)+fLt
                for tau in taus:
                    if rf+tau>La: continue                     # C cells inside U_{rho_f-Rc+tau}
                    Wt=1.0 if tau==0.0 else 0.9999*W(Rc-tau)
                    r=rf-Rc+tau; ef=math.exp(-c*(r-s1))
                    ya=1.5/pi*al*ef/Wt+(1/Wt-1)*CA
                    yb=1.5/pi*(be*ef+Fc*phi(r,s1)+Ey)/Wt+(1/Wt-1)*CB
                    A=ya+(1+wC)*CA; B=fw+yb+(1+wC)*CB
                    if tc*A<1:
                        a=(cst+tc*B)/(1-tc*A)
                        if a<best[0]: best=(a,(round(T,4),round(La,3),round(rf,3),round(tc*A,3),round(s1,4),round(tau,3)))
        T+=h
    return math.log10(best[0]),best[1]
