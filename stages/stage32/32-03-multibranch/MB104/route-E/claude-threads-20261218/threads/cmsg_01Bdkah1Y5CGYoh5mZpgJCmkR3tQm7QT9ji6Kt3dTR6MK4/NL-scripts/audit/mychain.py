# Auditor's own re-implementation of the R-chain with Lemma C / diamond start, plus floor variants F, F2, G.
import math
pi=math.pi
ell=math.acosh(1+math.sqrt(2))
sig=math.sqrt(1+(pi/ell)**2); cdec=1/sig; r1=math.asinh(cdec)
Rc=math.acosh(1/(math.tan(pi/8)*math.tan(pi/3)))
q0=math.cosh(ell/2)-1
TAU=5.0; SEEDMAX=4.8969; RSEED=10.78
seedT=RSEED+ell+2*math.log(1+math.exp(-RSEED))
def Kof(e):
    r=math.tanh(0.5); lam=2/(1-r*r); f=lam*lam*(math.exp(2*e)-1)
    return (((2/r)*(e+r*r/4*f)+r*f)/2+e)/e
def consts(tau):
    x=math.exp(-tau); e=-0.5*math.log(1-4*x)
    return e/(2*x), Kof(e)-1+math.exp(e)
def Ierr(Lp,d):
    u0=(Lp+d)/2
    if u0>=Lp: return 0.5*(Lp*math.exp(Lp)+math.sinh(Lp))
    v0=Lp-u0
    return 0.5*(u0*math.exp(Lp)+(math.exp(2*u0-Lp)-math.exp(-Lp))/2)+0.5*math.exp(d)*((math.exp(2*v0)-1)/2+v0)
def direct(T,Lp,d):
    tm=T-min((Lp+d)/2,Lp)-1
    if tm<TAU: return math.inf
    b,K1=consts(tm); return 2*b*K1*math.exp(1-T)*Ierr(Lp,d)
def err(T,s,La,d):
    top=max(La,SEEDMAX); E=direct(T,top,0)
    if E>=ell: return math.inf
    return direct(T,s,d)+2*math.asinh(math.sinh(E/2)*math.sinh(s)/math.sinh(top))
def supr(p,lo,hi):
    for _ in range(80):
        m=0.5*(lo+hi)
        if p(m): lo=m
        else: hi=m
    return lo
def dinv(D):  # inverse of D_h = 2 log(2 cosh(delta/2))
    return 0.0 if D<=2*math.log(2) else 2*math.acosh(math.exp(D/2)/2)
def bandA(lo,hi):  # area of {delta_h in [lo,hi)}: 1 D_s-type (2pi) + 3 D_c-type (Lemma B)
    one=2*pi*(math.cosh(hi)-math.cosh(lo))
    dc=2*pi*(math.cosh(hi)-1)+pi
    if lo>0: dc=min(dc,one/math.tanh(lo/2)**2)
    return one+3*dc
def nvert(D1,D2):  # vertex count with depth in [D1,D2) by l/2-discs (area pi q0 each)
    lo=dinv(D1-ell/2) if D1>ell/2 else 0.0
    return bandA(lo,dinv(D2+ell/2))/(pi*q0)
def floorlen(D):
    t=dinv(D); return 2*pi*math.sinh(t)*(1+3/math.tanh(t/2))
ROWS={"C''":(9,5.5,2/11,6/11),"K_near":(3,1.5,0.0,2/3),"C'":(11,49/6,2/7,26/49),"cone6":(7,5.5,6/11,6/11)}
STARTS=((1.2393,1.4755066988007923),(1.6,1.7859704209755831))
def run(row="C''",mode='old',eps0=0.235,t=2.0,e=2.055543,T1=12.0,T2=30.0,h=0.005,Gconst=8*pi,LFcoef=1.0):
    cst,tc,wC,wE=ROWS[row]; best=(math.inf,None)
    n=int(round((T2-T1)/h))
    for i in range(n):
        T=T1+i*h
        La=supr(lambda m: err(T,m,m,0)<ell,0.0,T)
        rf=supr(lambda m: err(T,m+1,La,1)<eps0 and T-m-2>=TAU,0.0,T)
        if T<seedT or T-La/2-1<TAU or rf-Rc<r1 or rf+ell>La or (La-ell)/2<1 or err(T,(La-ell)/2+1,La,1)>=eps0: continue
        fw=nvert(0.0,ell)+max(0.5,wE)*nvert(ell,T); Nlow=nvert(0.0,T); fL=nvert(T-ell,T)
        if mode=='old':
            T0=T-Rc; K=sig*floorlen(T0)+pi*nvert(T0,T); Ky=K; KC=K; extraC=(pi/3)*fL
        else:
            b1=bandA(dinv(T-Rc),dinv(T)); b2=bandA(dinv(T-ell-Rc),dinv(T))
            if mode in('F','F2'): K=sig*floorlen(T)
            else: K=LFcoef*floorlen(T)+Gconst
            Ky=K+b1
            if mode=='F': KC=K+0.0; extraC=None   # F alone keeps old Lemma C with floor T: shares lost on floor nbrs
            else: KC=K+b2; extraC=0.0
            if mode=='F':
                # Lemma C with floor at T (only deep neighbours share): own kites + deep shares lie in {D_h>=T-Rc};
                # part below T is in band [T-Rc,T); floor-neighbour shares lost <= (pi/3) f_L
                KC=K+b1; extraC=(pi/3)*fL
        sC=La-t
        # |C| <= Ca*a+Cb from plain decay
        Ca=2*pi*math.exp(-cdec*(sC-r1))/e; Cb=(KC+extraC)/e
        cands=[(r1,None)]+[(s1,u) for s1,u in STARTS if rf-Rc>=s1 and sC>=s1]
        for s1,u in cands:
            def Ehat(s):
                f=math.exp(-cdec*(s-s1))
                if u is None: return (2*pi*f,0.0)
                # E(s1) <= 2pi a - u|P|, |P| >= 2a+4-|C|-Nlow
                return ((2*pi-u*(2-Ca))*f, -u*(4-Cb-Nlow)*f)
            ya,yb=Ehat(rf-Rc); ca,cb=Ehat(sC)
            Ay=1.5/pi*ya; By=1.5/pi*(yb+Ky)
            AC=ca/e; BC=(cb+KC+extraC)/e
            A=Ay+(1+wC)*AC; B=fw+By+(1+wC)*BC
            if tc*A<1:
                v=(cst+tc*B)/(1-tc*A)
                if v<best[0]: best=(v,(round(T,4),round(La,3),round(rf,3),round(tc*A,3)))
    return math.log10(best[0]),best[1]
if __name__=='__main__':
    import sys
    from multiprocessing import Pool
    jobs=[(r,m,{}) for m in ('old','F','F2','G') for r in ("C''","K_near","C'","cone6")]
    jobs+=[("C''",'G',{'Gconst':4*pi}),("C''",'G',{'eps0':0.2357}),("C''",'G',{'h':0.001,'T1':16.5,'T2':17.3}),("C''",'G',{'eps0':0.13})]
    def f(j):
        r,m,kw=j; return j,run(r,m,**kw)
    with Pool(8) as p:
        for j,res in p.map(f,jobs): print(j,"%.4f"%res[0],res[1],flush=True)
