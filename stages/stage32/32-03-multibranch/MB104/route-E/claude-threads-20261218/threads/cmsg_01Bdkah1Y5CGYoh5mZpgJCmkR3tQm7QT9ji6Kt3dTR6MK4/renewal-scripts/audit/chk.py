# Independent check of Lemma Y chain: closed-form fixed point per T (M affine in a), min over T.
import sys, os, math
F='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4'
sys.path.insert(0, F+'/tight-scripts'); os.chdir(F+'/tight-scripts')
import shells as S, exactk as X
L=S.L; sig=S.sig; c=1/sig; r1=math.asinh(1/sig)
RC=math.acosh(1/(math.tan(math.pi/8)*math.tan(math.pi/3)))
def ann(lo,hi,k,cone_angle): # area of depth band around k defects (cone angle 2pi*cone_angle/(2pi))
    return k*cone_angle*(math.cosh(hi)-math.cosh(max(lo,0)))
AV=math.pi*(math.cosh(L/2)-1)  # cone half-disc area
def nl(s1,s2,k=4,ang=math.pi): return ann(s1-L/2,s2+L/2,k,ang)/AV
def fp(T,cst,tc,wC,wE,k=4,LFf=1.0,NLf=1.0,ang=math.pi,cc=c,shift=RC):
    Lam=X.Lam_cf(T); rf=X.rho_f(T)
    if not(X.checkT(T) and rf+L<Lam and rf-shift>=r1): return None
    T0=T-RC
    const_y=3/(2*math.pi)*(sig*LFf*k*(ang)*math.sinh(T0)+NLf*math.pi*nl(T0,T,k,ang))
    slope=lambda r: 3/(2*math.pi)*2*math.pi*math.exp(-cc*(r-shift-r1))
    fw=k*math.exp(S.logNv(L))+max(.5,wE)*nl(L,T,k,ang); fL=nl(T-L,T,k,ang)
    A=fw+const_y+(1+wC)*(const_y+fL); B=slope(rf)+(1+wC)*slope(Lam-L)
    if tc*B>=1: return None
    return (cst+tc*A)/(1-tc*B), B
def bound(cst=9,tc=5.5,wC=2/11,wE=6/11,**kw):
    best=None
    T=S.ch['R0']
    while T<60:
        v=fp(T,cst,tc,wC,wE,**kw)
        if v and (best is None or v[0]<best[0]): best=(v[0],T,v[1])
        T+=0.005
    return math.log10(best[0]),best[1],tc*best[2]
for lab,kw in [("C''",{}),("K_near",dict(cst=3,tc=1.5,wC=0,wE=2/3)),("C'",dict(cst=11,tc=49/6,wC=2/7,wE=26/49)),("cone6",dict(cst=7,wC=6/11))]:
    print("%-7s %.3f T*=%.2f  tc*B=%.3f"%((lab,)+bound(**kw)))
print("-- robustness (C'') --")
for lab,kw in [("L_F x2 (smooth defects)",dict(LFf=2)),("all depth counts with 2pi (smooth defects)",dict(ang=2*math.pi)),
               ("N_L x2",dict(NLf=2)),("shift 2*R_c",dict(shift=2*RC))]:
    print("%-45s %.3f T*=%.2f"%((lab,)+bound(**kw)[:2]))
print("-- smooth defects (O2\\O1 are degree-8 vertices of X1): effective k = k_cone + 2 k_smooth, depth-band/floor terms only --")
for ke in (5,6,7):
    print("k_eff=%d (fw near-term kept at 4)  %.3f T*=%.2f" % ((ke,)+bound(ang=math.pi*ke/4)[:2]))
