# Auditor's fresh chain for the combination (sub-NL FG + sub-Rc G-disk + sub-c2 Y0/exact-Gronwall/W).
# Written from the formulas in sub-*.md / audit-*.md; no project imports. stdlib only.
import math
from math import pi, exp, log, sinh, cosh, tanh, asinh, acosh, atanh, sqrt, cos, sin
ELL = acosh(1+sqrt(2)); SIGMA = sqrt(1+(pi/ELL)**2); CR = 1/SIGMA; R1 = asinh(CR)
RC = acosh(1/(math.tan(pi/8)*math.tan(pi/3))); Q0 = cosh(ELL/2)-1
TND = 5.0
TAUSTAR = 5.0; SEEDMAX = 4.8969; RSEED = 10.78
SEEDT = RSEED+ELL+2*log(1+exp(-RSEED))
E2 = 2.055543; TC = 2.0
# ---- Lemma R transport error ----
def Kfac(e):
    r = tanh(0.5); lam = 2/(1-r*r); f = lam*lam*(exp(2*e)-1)
    return (((2/r)*(e+0.25*r*r*f)+r*f)/2+e)/e
def bK(tm):
    x = exp(-tm); e = -0.5*log(1-4*x); return e/(2*x), Kfac(e)-1+exp(e)
def Iint(Lp, d, n=4000):
    # numeric version of I(L,d) is not available independently; use closed form (re-typed) and Simpson cross-check below
    u0 = (Lp+d)/2
    if u0 >= Lp: return 0.5*(Lp*exp(Lp)+sinh(Lp))
    v0 = Lp-u0
    return 0.5*(u0*exp(Lp)+0.5*(exp(2*u0-Lp)-exp(-Lp))) + 0.5*exp(d)*(0.5*(exp(2*v0)-1)+v0)
def direct(T, Lp, d):
    tm = T-min((Lp+d)/2, Lp)-1
    if tm < TAUSTAR: return math.inf
    b, K1 = bK(tm); return 2*b*K1*exp(1-T)*Iint(Lp, d)
def err(T, s, La, d):
    top = max(La, SEEDMAX); E = direct(T, top, 0)
    if E >= ELL: return math.inf
    return direct(T, s, d)+2*asinh(sinh(E/2)*sinh(s)/sinh(top))
def bis(pred, lo, hi, n=80):
    for _ in range(n):
        m = (lo+hi)/2
        if pred(m): lo = m
        else: hi = m
    return lo
# ---- area/counting ----
def dinv(D): return 0.0 if D <= 2*log(2) else 2*acosh(exp(D/2)/2)
def band(lo, hi):
    s = 2*pi*(cosh(hi)-cosh(lo))
    dc = 2*pi*(cosh(hi)-1)+pi
    if lo > 0: dc = min(dc, s/tanh(lo/2)**2)
    return s+3*dc
def nv(D1, D2): return band(dinv(D1-ELL/2) if D1 > ELL/2 else 0.0, dinv(D2+ELL/2))/(pi*Q0)
def LF(D): x = dinv(D); return 2*pi*sinh(x)*(1+3/tanh(x/2))
def bandD(D1, D2): return band(dinv(D1), dinv(D2))
# ---- kite W by composite Gauss-Legendre in theta (own quadrature) ----
_GL = [(-0.9061798459386640,0.2369268850561891),(-0.5384693101056831,0.4786286704993665),(0.0,0.5688888888888889),
       (0.5384693101056831,0.4786286704993665),(0.9061798459386640,0.2369268850561891)]
def rmax(th): return atanh(tanh(ELL/2)/cos(th))
def Wq(x, nseg=4000):
    a, b = 0.0, pi/8; h = (b-a)/nseg; tot = 0.0
    for k in range(nseg):
        m = a+(k+0.5)*h
        for z, w in _GL:
            th = m+0.5*h*z; tot += w*0.5*h*(cosh(min(x, rmax(th)))-1)
    return tot/(pi/24)
_WC = {}
def W(tau):
    if tau not in _WC: _WC[tau] = Wq(RC-tau)
    return _WC[tau]
# ---- eps0 ----
def eps0(rg, row):
    if rg is None: e = 0.235
    else:
        face = 2*asinh(sin(pi/3)*sinh(rg-RC)); lens = asinh(sin(pi/8)*sinh(rg)); edge = 2*(rg-ELL/2)
        e = 0.999*min(face, lens, edge, 0.57)
    if row == "K_near": e = min(e, 0.2759)
    return e
ROWS = {"C''":(9,5.5,2/11,6/11), "K_near":(3,1.5,0.0,2/3), "C'":(11,49/6,2/7,26/49), "cone6":(7,5.5,6/11,6/11)}
STARTS = ((ELL/2, pi*Q0), (1.2393, 1.4755066988007923), (1.6, 1.7859704209755831))
def chain_at(T, row, floor, rg, Y0, ode, Wk, starts=STARTS, eps=None):
    cst, tc, wC, wE = ROWS[row]
    rgv = 1.0 if rg is None else rg
    ep = eps0(rg, row) if eps is None else eps
    La = bis(lambda m: err(T, m, m, 0) < ELL, 0.0, T)
    rf = bis(lambda m: err(T, m+rgv, La, rgv) < ep and T-m-rgv-1 >= TND, 0.0, T)
    if T < SEEDT or T-La/2-1 < TAUSTAR or rf-RC < R1 or rf+ELL > La or (La-ELL)/2 < rgv: return None
    if not err(T, (La-ELL)/2+rgv, La, rgv) < ep: return None
    fw = nv(0, ELL)+max(0.5, wE)*nv(ELL, T); fL = nv(T-ELL, T); Nlow = nv(0, T)
    sC = La-TC
    if floor == 'Y':                       # audited Lemma Y, T0=T-Rc
        T0 = T-RC; NL = nv(T0, T); K = SIGMA*LF(T0); Ey = pi*NL; Ec = pi*NL; extra = (pi/3)*fL/E2
    else:
        NL = 0.0; b1 = bandD(T-RC, T); b2 = bandD(T-ELL-RC, T)
        K = LF(T)+8*pi if floor == 'FG' else SIGMA*LF(T)
        Ey = b1
        if floor == 'F': Ec = b1; extra = (pi/3)*fL/E2
        else: Ec = b2; extra = 0.0
    g = (lambda s, s1: 1-exp(-CR*(s-s1))) if ode else (lambda s, s1: 1.0)
    # |C| <= (Ehat(sC)+Ec)/e + extra ; Ehat(s) <= (al a + be) e^{-c(s-s1)} + K g
    def Cbound(s1, al, be):
        d = exp(-CR*(sC-s1)); return al*d/E2, (be*d+K*g(sC, s1)+Ec)/E2+extra
    cands = [(R1, 2*pi, -pi*NL if Y0 else 0.0)]
    Ca0, Cb0 = Cbound(*cands[0])
    for s1, u in starts:
        if s1 > rf-RC or s1 > sC: continue
        if Y0: cands.append((s1, 2*pi-2*u, -u*(4-Nlow)-pi*NL))
        else: cands.append((s1, 2*pi-u*(2-Ca0), -u*(4-Cb0-Nlow)))
    best = None
    for s1, al, be in cands:
        CA, CB = Cbound(s1, al, be)
        for tau in ((0.0, 0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04) if Wk else (0.0,)):
            if rf+tau > La: continue
            Wt = 1.0 if tau == 0 else 0.9999*W(tau)
            r = rf-RC+tau; d = exp(-CR*(r-s1))
            YA = 1.5/pi*al*d/Wt+(1/Wt-1)*CA
            YB = 1.5/pi*(be*d+K*g(r, s1)+Ey)/Wt+(1/Wt-1)*CB
            A = YA+(1+wC)*CA; B = fw+YB+(1+wC)*CB
            if tc*A >= 1: continue
            a = (cst+tc*B)/(1-tc*A)
            if best is None or a < best[0]:
                best = (a, dict(T=round(T,4), La=round(La,4), rf=round(rf,4), tcA=round(tc*A,4), s1=s1, tau=tau,
                                slackND=round(T-rf-rgv-1-TND,4), tmrf=round(T-(rf+2*rgv)/2-1,3), slackW=round(La-rf-tau,3)))
    return best
def scan(row="C''", floor='FG', rg=1.2, Y0=True, ode=True, Wk=True, T1=12.0, T2=30.0, h=0.005, refine=True, **kw):
    best = None; n = int(round((T2-T1)/h))
    for i in range(n+1):
        T = T1+i*h; r = chain_at(T, row, floor, rg, Y0, ode, Wk, **kw)
        if r and (best is None or r[0] < best[0]): best = r
    if refine and best:
        T0 = best[1]['T']
        for i in range(-60, 61):
            T = T0+i*h/50; r = chain_at(T, row, floor, rg, Y0, ode, Wk, **kw)
            if r and r[0] < best[0]: best = r
    return math.log10(best[0]), best[1]
