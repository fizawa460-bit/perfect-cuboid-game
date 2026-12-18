# chain3 = chain2 + Lemma K-prof (sub-K1.md) as option K='prof'.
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
        for k, v in kw.items(): setattr(self, k, v)
    def m(self, k): return self.mul.get(k, 1.0)

# ---- Lemma K-prof pieces: weights m(u)=min(e^u, e^{d+L-u}), split at u0=min((L+d)/2, L) ----
def J0(L, d):            # int_0^L m(u) du
    u0 = min((L + d) / 2, L); v0 = L - u0
    return (exp(u0) - 1) + exp(d) * (exp(v0) - 1)
def I0s(L, d):           # int_0^L m(u) sinh(L-u) du
    u0 = min((L + d) / 2, L); v0 = L - u0
    A = 0.5 * (u0 * exp(L) - 0.5 * (exp(2 * u0 - L) - exp(-L)))
    B = exp(d) * 0.5 * (0.5 * (exp(2 * v0) - 1) - v0)
    return A + B
def I1x(L, d):           # int_0^L m(u) e^{-2v(u)} sinh(L-u) du, v = distance to the endpoint whose profile is used
    u0 = min((L + d) / 2, L); v0 = L - u0
    A = 0.5 * (0.5 * exp(L) * (1 - exp(-2 * u0)) - u0 * exp(-L))
    B = exp(d) * 0.5 * (v0 - 0.5 * (1 - exp(-2 * v0)))
    return A + B
def I2s(L, d):           # int_0^L m(u)^2 sinh(L-u) du
    u0 = min((L + d) / 2, L); v0 = L - u0
    A = 0.5 * (exp(L) * (exp(u0) - 1) - (exp(3 * u0 - L) - exp(-L)) / 3)
    B = exp(2 * d) * 0.5 * ((exp(3 * v0) - 1) / 3 - (exp(v0) - 1))
    return A + B
# ---- prof2: two-ended profile on the circle, perpendicular component only (sub-K1 Lemma K-prof, part (b2)) ----
def _gl(n):              # Gauss-Legendre nodes/weights on [-1,1]
    xs, ws = [], []
    for i in range(1, n + 1):
        x = cos(pi * (i - 0.25) / (n + 0.5))
        for _ in range(100):
            p0, p1 = 1.0, x
            for k in range(2, n + 1): p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
            dp = n * (x * p1 - p0) / (x * x - 1); dx = p1 / dp; x -= dx
            if abs(dx) < 1e-16: break
        xs.append(x); ws.append(2 / ((1 - x * x) * dp * dp))
    return xs, ws
GLX, GLW = _gl(40)
def minlin(p0, p1, q0, q1):   # int_{-1}^{1} min(p0+p1 t, q0+q1 t) dt
    f = lambda t: min(p0 + p1 * t, q0 + q1 * t)
    if p1 == q1: return 2 * min(p0, q0)
    ts = (q0 - p0) / (p1 - q1)
    if ts <= -1 or ts >= 1: return f(-1) + f(1)
    return (f(-1) + f(ts)) * (ts + 1) / 2 + (f(ts) + f(1)) * (1 - ts) / 2
def Fperp(u, L, d, R):        # 2 int_{-1}^1 min(2X_c, 2e^d X_1) dt  (>= int |sin th| min(e^{d_c}, e^d e^{d_1}) dth)
    cR, sR = cosh(R), sinh(R); ed = exp(d)
    return 4 * minlin(cosh(u) * cR, sinh(u) * sR, ed * cosh(L - u) * cR, -ed * sinh(L - u) * sR)
def _kinks(L, d, R):          # u where the crossing t* hits +-1 (integrand is analytic between)
    ks = []
    for g in (lambda u: cosh(u + R) - exp(d) * cosh(L - u - R), lambda u: cosh(u - R) - exp(d) * cosh(L - u + R)):
        a, b = 0.0, L
        if g(a) * g(b) < 0:
            for _ in range(200):
                m = (a + b) / 2
                if g(a) * g(m) <= 0: b = m
                else: a = m
            ks.append((a + b) / 2)
    return sorted(ks)
def Ilin2(L, d, R):           # int_0^L Fperp(u) sinh(L-u) du, Gauss-Legendre on the analytic pieces
    pts = [0.0] + [k for k in _kinks(L, d, R) if 0 < k < L] + [L]
    tot = 0.0
    for a, b in zip(pts[:-1], pts[1:]):
        h = (b - a) / 2; c = (a + b) / 2
        tot += h * sum(w * Fperp(c + h * x, L, d, R) * sinh(L - c - h * x) for x, w in zip(GLX, GLW))
    return tot
def direct_prof(T, L, d, cf):
    tm = T - min((L + d) / 2, L) - 1
    if tm < TAUSTAR: return math.inf
    R = cf.R; tR = tm + 1 - R
    if tR < TAUSTAR: return math.inf
    eR = eps_of(tR); M = exp(2 * eR) - 1 - 2 * eR
    if cf.K == 'prof2': lin = Ilin2(L, d, R) / (pi * sinh(R))
    else: lin = (4 / pi) / tanh(R) * (I0s(L, d) + I1x(L, d))
    if getattr(cf, 'nlprof', True):   # M(eps) <= (M*/eps*^2) eps^2 with local eps_R(u) <= 2 btil_R e^{R-D(u)}
        nonl = 2 * btil(tR) * exp(2 * R) * G2(R) * (M / eR ** 2) * exp(-T) * I2s(L, d)
    else:                              # uniform linearisation M <= (M*/eps*) eps_R(u)
        nonl = exp(R) * G2(R) * (M / eR) * I0s(L, d)
    e1 = eps_of(tm + 1)
    pt = btil(tm + 1) * exp(e1) * J0(L, d)
    return cf.m('err') * 2 * exp(-T) * (btil(tR) * (lin + nonl) + pt)
def direct(T, L, d, cf):
    if cf.K in ('prof', 'prof2'): return direct_prof(T, L, d, cf)
    if cf.K == 'star_a':   # part (a) only: K* uniform gradient (R ball) + translation term without cosh, sinh weight
        tm = T - min((L + d) / 2, L) - 1
        if tm < TAUSTAR or tm + 1 - cf.R < TAUSTAR: return math.inf
        tR = tm + 1 - cf.R; eR = eps_of(tR); M = exp(2 * eR) - 1 - 2 * eR
        g = G1(cf.R) + G2(cf.R) * M / eR
        return cf.m('err') * 2 * exp(-T) * (btil(tR) * exp(cf.R) * g * I0s(L, d) + btil(tm + 1) * exp(eps_of(tm + 1)) * J0(L, d))
    tm = T - min((L + d) / 2, L) - 1
    if tm < TAUSTAR: return math.inf
    K1 = K1_old(tm) if cf.K == 'old' else K1_star(tm, cf.R, cf.pt)
    return cf.m('err') * 2 * btil(tm) * K1 * exp(1 - T) * Iint(L, d)
def rotcoef(T, top, cf, grid=0):
    # sup over L- in [ELL, top] of sinh(E(L-)/2)/sinh(L-). For K='prof' the sup is at L- = top (sub-K1 Lemma M,
    # checked by check_rot.py); grid>0 recomputes the sup on a grid as a cross-check.
    E = direct(T, top, 0, cf)
    if E >= ELL: return math.inf, E
    best = sinh(E / 2) / sinh(top)
    for k in range(grid + 1 if grid else 0):
        L = ELL + (top - ELL) * k / grid
        best = max(best, sinh(direct(T, L, 0, cf) / 2) / sinh(L))
    return best, E
def err(T, s, La, d, cf):
    top = max(La, SEEDMAX); rc, E = rotcoef(T, top, cf)
    if rc == math.inf: return math.inf
    return direct(T, s, d, cf) + 2 * asinh(rc * sinh(s))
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
    if getattr(cf, 'shellK', True) and T - La < L2: return None   # shellK ball {depth > T-Lambda} defect-free (was only a diagnostic in chain2)
    if T - La / 2 - 1 < TAUSTAR or rf - RC < R1 or rf + ELL > La or (La - ELL) / 2 < rg: return None
    if not err(T, (La - ELL) / 2 + rg, La, rg, cf) < ep: return None
    wf = max(0.5, wE)
    b1 = bandD(T - RC, T) * cf.m('b1')
    b2 = bandD(T - (2.0 if cf.Ct else ELL + RC), T) * cf.m('b2')
    K = (LF(T) * cf.m('LF') + 8 * pi)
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

def scan_fast(row, cf, T1=11.0, T2=24.0):
    # coarse 0.05 grid, then 0.005 grid on +-0.15 around the coarse best, then the same fine refinement as scan()
    best = None
    for i in range(int(round((T2 - T1) / 0.05)) + 1):
        T = T1 + i * 0.05; r = at(T, row, cf)
        if r and (best is None or r[0] < best[0]): best = r
    if best is None: return math.inf, None
    Tc = best[1]['T']
    for i in range(-30, 31):
        T = Tc + i * 0.005; r = at(T, row, cf)
        if r and r[0] < best[0]: best = r
    T0 = best[1]['T']
    for i in range(-60, 61):
        r = at(T0 + i * 0.0001, row, cf)
        if r and r[0] < best[0]: best = r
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
    out['ND T-rf-rg-1-2log2'] = out['slackND']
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
