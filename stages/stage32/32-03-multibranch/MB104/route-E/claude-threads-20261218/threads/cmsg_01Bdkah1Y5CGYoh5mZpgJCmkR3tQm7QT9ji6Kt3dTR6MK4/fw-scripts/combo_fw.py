# combo.py -- one combined route-E chain (rewritten from the formulas of the audited chain, Cterm-scripts/audit/chain.py)
# with switchable options:
#   (a) sub-NL : floor in {'Y' (Lemma Y, floor T0=T-D), 'F' (Lemma F, floor T), 'F2' (+F2), 'FG' (+F2 +G-floor)}
#   (b) sub-Rc : rg (good-disk radius, eps0 from Lemma G-disk), D>Rc (Lemma Y', only with floor 'Y')
#   (c) sub-c2 : Y0 (keep -pi|C| [-pi N_L] at the start), ode (exact Groenwall), W (kite distance, tau grid)
# No project imports.  Only python3 stdlib.
# fw-scripts additions (sub-fw.md):
#   FH  : Lemma FH (Dirichlet half-cells): floor vertices counted with smooth-vertex area a_s(r) per vertex,
#         n(<T) <= [k*2pi(cosh y_r -1) + pi*m1 - D]/a_s(r) + m1/2,  y_r = Dinv(T+r), k=4, m1=3 (type (3,1));
#         also N_{<T} (Nlow) <= same count (D=0).
#   rfh : region radius r in [ELL/2, Rc]  (0.80 optimal for e^r/a_s(r))
#   FD  : Lemma FD: floor regions and deep-cell overflow below T are disjoint -> subtract D=b1 from the floor
#         area when the y-overflow coefficient beats the floor coefficient (checked in code).
#   Ct  : Lemma Ct: C-share overflow lies in {T-t <= D_h < T} (t=TC=2), not {T-ELL-Rc <= D_h < T}.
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
# ---------------- transport / error (Lemma R) ----------------
def _K(e):
    r=math.tanh(0.5); lam=2/(1-r*r); f=lam*lam*(math.exp(2*e)-1)
    return (((2/r)*(e+r*r*f/4)+r*f)/2+e)/e
def _bk(tm):
    x=math.exp(-tm); e=-0.5*math.log(1-4*x)
    return e/(2*x), _K(e)-1+math.exp(e)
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
from kite_area import a_s as _a_s
_AS={}
def a_s(r):
    k=round(r,6)
    if k not in _AS: _AS[k]=_a_s(r,4000)*0.9999
    return _AS[k]
KDEF=4; M1=3
def nFH(T,r,Dsub=0.0):
    y=Dinv(T+r)
    return (KDEF*2*pi*(math.cosh(y)-1)+pi*M1-Dsub)/a_s(r)+M1/2
def bound(row="C''",floor='Y',D=None,rg=None,Y0=False,Y0N=True,ode=False,Wk=False,T1=12.0,T2=30.0,h=0.005,starts=STARTS,info=False,
          FH=False,rfh=0.80,FD=False,Ct=False,mul=None):
    cst,tc,wC,wE=ROWS[row]
    rgv=1.0 if rg is None else rg
    eps0=eps0_of(rg,row)
    Dfl=Rc if D is None else D
    assert floor=='Y' or D is None, "Y' (free T0) only applies to the T0-floor"
    assert Dfl>=Rc
    taus=TAUS if Wk else (0.0,)
    best=(math.inf,None); T=T1
    while T<T2:
        La=supb(lambda m: err(T,m,m,0)<ELL,0.0,T)
        rf=supb(lambda m: err(T,m+rgv,La,rgv)<eps0 and T-m-rgv-1>=TAU,0.0,T)
        ok=(T>=seedT and T-La/2-1>=TAU and rf-Rc>=r1 and rf+ELL<=La and (La-ELL)/2>=rgv
            and err(T,(La-ELL)/2+rgv,La,rgv)<eps0)
        if ok:
            wf=max(0.5,wE)
            if FH:
                Nlow=nFH(T,ELL/2)
                fw=(1-wf)*nv(0.0,ELL)+wf*nFH(T,rfh)       # weight 1 below ELL = wf + (1-wf)
            else:
                fw=nv(0.0,ELL)+wf*nv(ELL,T); Nlow=nv(0.0,T)
            fL=nv(T-ELL,T)
            sC=La-TC; kC=(2*pi/3)/E2
            # ---- floor model: Ehat(s) = A(U_s) - pi|C| - pi*NL ; forcing Fc ; extras Ey (y) / Ec (|C|) ; fLt
            if floor=='Y':
                T0=T-Dfl
                if math.sinh(Dinv(T0))<c: T+=h; continue      # Y' lower limit pi sinh(Dinv T0) >= pi/sigma
                NL=nv(T0,T); Fc=SIG*LF(T0); Ey=pi*NL; Ec=pi*NL; fLt=(pi/3)/E2*fL
            else:
                NL=0.0; b1=bandD(T-Rc,T)
                Fc=(LF(T)+8*pi) if floor=='FG' else SIG*LF(T)
                Ey=b1
                if floor in('F2','FG'): Ec=bandD(T-(TC if Ct else ELL+Rc),T); fLt=0.0
                else: Ec=b1; fLt=(pi/3)/E2*fL
            fwD=0.0
            if FD:
                assert FH and floor!='Y'
                # y-overflow coefficient (3/2pi)/W >= 3/2pi ; floor coefficient wf/a_s(r)
                assert 1.5/pi > wf/a_s(rfh)
                fwD=wf*Ey/a_s(rfh)                          # = wf*(nFH(D=0)-nFH(D=b1)), with D=b1=Ey
            if mul:
                fw*=mul.get('fw',1); fwD*=mul.get('fw',1); Fc*=mul.get('LF',1); Ey*=mul.get('b1',1); Ec*=mul.get('b2',1); Nlow*=mul.get('Nlow',1)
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
                if Y0: cands.append((s1,2*pi-2*u,-u*(4-Nlow)-pi*NLs))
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
                    A=ya+(1+wC)*CA; B=fw-fwD+yb+(1+wC)*CB
                    if tc*A<1:
                        a=(cst+tc*B)/(1-tc*A)
                        if a<best[0]: best=(a,(round(T,4),round(La,3),round(rf,3),round(tc*A,3),round(s1,4),round(tau,3)))
        T+=h
    return math.log10(best[0]),best[1]
