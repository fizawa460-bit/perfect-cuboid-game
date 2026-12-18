# LF-scripts copy of combo2/chain2.py + option cf.lamF (funnel coefficient on L_F in G-floor).
# combo2: fresh integrated chain for route-E upper bound.
# a+b+c base (FG floor, G-disk, Y0/ode/W) + K*(R)+ND (sub-st) + FH/FD/Ct (sub-fw).
# Written from the formulas in combo.md, sub-st.md, sub-fw.md and their audits. stdlib only, no project imports.
import math
from math import pi, exp, log, sinh, cosh, tanh, asinh, acosh, atanh, sqrt, cos, sin, tan, asin, acos

ELL = acosh(1 + sqrt(2))                 # shortest edge length l
HL = ELL / 2
SIG = sqrt(1 + (pi / ELL) ** 2)          # sigma
CDEC = 1 / SIG                           # decay rate c
R1 = asinh(CDEC)
RC = acosh(1 / (tan(pi / 8) * tan(pi / 3)))   # kite circumradius R_c
Q0 = cosh(HL) - 1
L2 = 2 * log(2)
TAUSTAR = 5.0                            # path-depth threshold (E19 21.1)
SEEDMAX = 4.8969
E2 = 2.055543                            # e(2), lemma C (safe side)

def dh_of_delta(d): return 2 * log(2 * cosh(d / 2))
def Dinv(D): return 0.0 if D <= L2 else 2 * acosh(exp(D / 2) / 2)

P = dict(RSEED=10.78)
def seedT(): return dh_of_delta(P['RSEED']) + ELL      # = R_seed + l + 2log(1+e^{-R_seed})

# ---------- kite area a_s(r): closed form (right triangle + sector), 16 half-kites ----------
def a_s(r):
    if r <= HL: return 16 * (pi / 8) * (cosh(r) - 1)
    th = acos(tanh(HL) / tanh(r))                       # angle where boundary line hits radius r
    th = min(th, pi / 8)
    beta = acos(min(1.0, cosh(HL) * sin(th)))           # right triangle (legs: HL adjacent), angles th, beta, pi/2
    tri = pi / 2 - th - beta
    return 16 * (tri + (pi / 8 - th) * (cosh(r) - 1))
def W(tau): return 1.0 if tau == 0 else a_s(RC - tau) / (2 * pi / 3)

# ---------- transport ----------
def eps_of(D): return -0.5 * log(1 - 4 * exp(-D))
def btil(D): return eps_of(D) / (2 * exp(-D))
def K1_old(tm):
    e = eps_of(tm); r = tanh(0.5); lam = 2 / (1 - r * r); f = lam * lam * (exp(2 * e) - 1)
    Kf = (((2 / r) * (e + r * r * f / 4) + r * f) / 2 + e) / e
    return Kf - 1 + exp(e)
def G1(R): return 4 / (pi * sinh(R))
def JR(R): return sinh(R) + R - (sinh(R) - R) / tanh(R / 2) ** 2
def G2(R): return 0.5 * JR(R) * (2 - 1 / cosh(R))
def K1_star(tm, R, pt=True):
    tR = tm + 1 - R
    if tR < TAUSTAR: return math.inf        # R-ball around path point must be tau*-deep
    eR = eps_of(tR); M = exp(2 * eR) - 1 - 2 * eR
    g = G1(R) + G2(R) * M / eR
    e = eps_of(tm)
    return exp(R - 1) * (btil(tR) / btil(tm)) * g + (exp(e - 1) if pt else exp(e))
def Iint(L, d):          # int_0^L min(e^u, e^{d+L-u}) cosh(L-u) du, closed form
    u0 = (L + d) / 2
    if u0 >= L: return 0.5 * (L * exp(L) + sinh(L))
    v0 = L - u0
    return 0.5 * (u0 * exp(L) + 0.5 * (exp(2 * u0 - L) - exp(-L))) + 0.5 * exp(d) * (0.5 * (exp(2 * v0) - 1) + v0)

class Cfg:
    def __init__(self, **kw):
        self.K = 'old'; self.R = 1.0; self.pt = True; self.tND = TAUSTAR
        self.FH = False; self.FD = False; self.Ct = False; self.rfh = 0.80; self.rN = HL
        self.mul = {}; self.eps_override = None; self.E2 = E2
        self.lamF = 1.0   # funnel option: K = lamF*L_F(T) + 8pi (lamF=1: audited G-floor; lamF<1 only under an unproved funnel lemma)
        for k, v in kw.items(): setattr(self, k, v)
    def m(self, k): return self.mul.get(k, 1.0)

def direct(T, L, d, cf):
    tm = T - min((L + d) / 2, L) - 1
    if tm < TAUSTAR: return math.inf
    K1 = K1_old(tm) if cf.K == 'old' else K1_star(tm, cf.R, cf.pt)
    return cf.m('err') * 2 * btil(tm) * K1 * exp(1 - T) * Iint(L, d)
def err(T, s, La, d, cf):
    top = max(La, SEEDMAX); E = direct(T, top, 0, cf)
    if E >= ELL: return math.inf
    return direct(T, s, d, cf) + 2 * asinh(sinh(E / 2) * sinh(s) / sinh(top))
def sup(pred, lo, hi, n=70):
    for _ in range(n):
        mid = (lo + hi) / 2
        if pred(mid): lo = mid
        else: hi = mid
    return lo

# ---------- areas / counts (worst type: one D_s + three D_c, Lemma B) ----------
def band(lo, hi):
    s = 2 * pi * (cosh(hi) - cosh(lo))
    dc = 2 * pi * (cosh(hi) - 1) + pi
    if lo > 0: dc = min(dc, s / tanh(lo / 2) ** 2)
    return s + 3 * dc
def bandD(D1, D2): return band(Dinv(D1), Dinv(D2))
def nv(D1, D2): return band(Dinv(D1 - HL) if D1 > HL else 0.0, Dinv(D2 + HL)) / (pi * Q0)
def LF(D): x = Dinv(D); return 2 * pi * sinh(x) * (1 + 3 / tanh(x / 2))
def nFH(T, r, Dsub=0.0, k=4, m1=3):   # Lemma FH, type (3,1)
    y = Dinv(T + r); return (k * 2 * pi * (cosh(y) - 1) + pi * m1 - Dsub) / a_s(r) + m1 / 2

# ---------- eps0 (G-disk) ----------
def eps0(rg, row):
    face = 2 * asinh(sin(pi / 3) * sinh(rg - RC)); lens = asinh(sin(pi / 8) * sinh(rg)); edge = 2 * (rg - HL)
    lim = [face, lens, edge, 0.57]
    if row == 'K_near': lim.append(0.27665)     # N3
    return 0.999 * min(lim)

ROWS = {"C''": (9, 5.5, 2 / 11, 6 / 11, 1.2), "K_near": (3, 1.5, 0.0, 2 / 3, 1.02),
        "C'": (11, 49 / 6, 2 / 7, 26 / 49, 1.2), "cone6": (7, 5.5, 6 / 11, 6 / 11, 1.2)}
STARTS = ((HL, pi * Q0), (1.2393, 1.4755066988007923), (1.6, 1.7859704209755831))   # (s1, u): disk-l/2, S, DIA
TAUS = tuple(0.005 * k for k in range(9))

def at(T, row, cf):
    cst, tc, wC, wE, rg = ROWS[row]
    tc = tc * cf.m('tc'); wC = wC * cf.m('wC'); cst = cst * cf.m('cst')
    ep = (cf.eps_override or eps0(rg, row)) * cf.m('eps0')
    if T < seedT(): return None
    La = sup(lambda x: err(T, x, x, 0, cf) < ELL, 0.0, T) + cf.mul.get('dLa', 0.0)
    rf = sup(lambda x: err(T, x + rg, La, rg, cf) < ep and T - x - rg - 1 >= cf.tND, 0.0, T) + cf.mul.get('drf', 0.0)
    if T - La / 2 - 1 < TAUSTAR or rf - RC < R1 or rf + ELL > La or (La - ELL) / 2 < rg: return None
    if not err(T, (La - ELL) / 2 + rg, La, rg, cf) < ep: return None
    wf = max(0.5, wE)
    b1 = bandD(T - RC, T) * cf.m('b1')
    b2 = bandD(T - (2.0 if cf.Ct else ELL + RC), T) * cf.m('b2')
    K = (cf.lamF * LF(T) * cf.m('LF') + 8 * pi)
    if cf.FH:
        Nlow = nFH(T, cf.rN)
        fw = (1 - wf) * nv(0, ELL) + wf * nFH(T, cf.rfh)
        fwD = 0.0
        if cf.FD:
            coef = wf / a_s(cf.rfh)
            assert coef < 1.5 / pi          # FD coefficient comparison (W<=1 makes the y side >= 3/2pi)
            fwD = coef * b1
    else:
        Nlow = nv(0, T); fw = nv(0, ELL) + wf * nv(ELL, T); fwD = 0.0
    fw *= cf.m('fw'); fwD *= cf.m('fw'); Nlow *= cf.m('Nlow')
    e2v = cf.E2
    sC = La - 2.0
    cands = [(R1, 2 * pi, 0.0)] + [(s1, (2 * pi - 2 * u) * cf.m('alpha'), -u * (4 - Nlow))
                                   for s1, u in STARTS if s1 <= rf - RC and s1 <= sC]
    best = None
    for s1, al, be in cands:
        dC = exp(-CDEC * (sC - s1))
        CA = cf.m('C') * al * dC / e2v
        CB = cf.m('C') * ((be * dC + K * (1 - dC) + b2) / e2v)
        for tau in TAUS:
            if rf + tau > La: continue
            Wt = 1.0 if tau == 0 else 0.9999 * W(tau)
            r = rf - RC + tau; dy = exp(-CDEC * (r - s1))
            YA = 1.5 / pi * al * dy / Wt + (1 / Wt - 1) * CA
            YB = 1.5 / pi * (be * dy + K * (1 - dy) + b1) / Wt + (1 / Wt - 1) * CB
            A = YA + (1 + wC) * CA
            B = fw - fwD + YB + (1 + wC) * CB
            if tc * A >= 1: continue
            a = (cst + tc * B) / (1 - tc * A)
            if best is None or a < best[0]:
                best = (a, dict(T=T, La=La, rf=rf, tcA=tc * A, s1=s1, tau=tau, rg=rg))
    return best

def scan(row, cf, T1=11.0, T2=24.0, h=0.005):
    best = None
    for i in range(int(round((T2 - T1) / h)) + 1):
        T = T1 + i * h; r = at(T, row, cf)
        if r and (best is None or r[0] < best[0]): best = r
    if best is None: return math.inf, None
    T0 = best[1]['T']
    for i in range(-60, 61):
        T = T0 + i * h / 50
        r = at(T, row, cf)
        if r and r[0] < best[0]: best = r
    # also try exactly seedT (pinned rows)
    r = at(seedT() + 1e-12, row, cf)
    if r and r[0] < best[0]: best = r
    return math.log10(best[0]), best[1]

def diagnostics(info, row, cf):
    T, La, rf, rg = info['T'], info['La'], info['rf'], info['rg']
    out = {}
    out['slackND'] = T - rf - rg - 1 - L2                      # ball B(x,rf+rg) 1-nbhd defect-free
    out['tm_La'] = T - La / 2 - 1                              # Lambda / rotation path depth
    out['tm_rf'] = T - (rf + 2 * rg) / 2 - 1                   # rho_f path depth
    out['Rball_min'] = min(out['tm_La'], out['tm_rf']) + 1 - (cf.R if cf.K != 'old' else 1.0)
    out['T-seedT'] = T - seedT()
    out['F2seed_delta(T-l)-Rseed'] = Dinv(T - ELL) - P['RSEED']
    out['shellK T-La-2log2'] = T - La - L2
    out['W rf+tau<=La'] = La - rf - info['tau']
    out['kappa_T-2l (face start, unused)'] = T - La - 2 * ELL
    if cf.FH:
        x = Dinv(T); y = Dinv(T + cf.rfh)
        out['FH y_r-x-r'] = y - x - cf.rfh
        out['FH r in [l/2,Rc]'] = (HL <= cf.rfh <= RC)
        out['FD coef wf/a_s'] = max(0.5, ROWS[row][3]) / a_s(cf.rfh)
    out['Ct band lower T-2 - 2log2'] = T - 2 - L2
    return out
