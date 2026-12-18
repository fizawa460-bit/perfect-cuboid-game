# chain4 = chain3 (K='prof2', R=2) + the two audit-K1 safe fixes, numpy transport:
#  (1) X1 -> max(cosh R, X1) in F(s) (makes E monotone in L; audit-K1 (b));
#  (2) rotation sup = rho(top)*(1+1e-4) (audit-K1 (c));  overall E * (1+1e-6) quadrature margin.
# Options for sub-next lemmas are added at the bottom (cf.tcmode etc.).
import math, numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chain3 as c3
from chain3 import *
SAFE = 1 + 1e-6; DELTA = 1e-4
_x, _w = np.polynomial.legendre.leggauss(16)
def snodes(L, d, panels=6):
    s0 = min((L + d) / 2, L); pts = [0.0, s0, L] if 0 < s0 < L else [0.0, L]
    xs = []; ws = []
    for a, b in zip(pts[:-1], pts[1:]):
        e = np.linspace(a, b, panels + 1)
        for lo, hi in zip(e[:-1], e[1:]):
            xs.append((hi - lo) / 2 * _x + (hi + lo) / 2); ws.append((hi - lo) / 2 * _w)
    return np.concatenate(xs), np.concatenate(ws)
def tint(s, L, d, R):
    cR, sR, ed = cosh(R), sinh(R), exp(d)
    a1 = 2 * np.cosh(s) * cR; b1 = 2 * np.sinh(s) * sR
    a2 = 2 * ed * np.cosh(L - s) * cR; b2 = -2 * ed * np.sinh(L - s) * sR; c = 2 * ed * cR
    def g(t): return np.minimum(a1[:, None] + b1[:, None] * t, np.maximum(a2[:, None] + b2[:, None] * t, c))
    with np.errstate(divide='ignore', invalid='ignore'):
        cand = [np.full_like(s, -1.0), np.full_like(s, 1.0), (a2 - a1) / (b1 - b2), (c - a2) / b2, (c - a1) / b1]
    P = np.stack(cand, axis=1); P = np.where(np.isfinite(P), P, -1.0); P = np.clip(P, -1, 1); P.sort(axis=1)
    G = g(P)
    return 2 * np.sum((G[:, 1:] + G[:, :-1]) / 2 * (P[:, 1:] - P[:, :-1]), axis=1)
def E4(T, L, d, cf):
    R = cf.R; tm1 = T - min((L + d) / 2, L); tR = tm1 - R
    if tm1 - 1 < TAUSTAR or tR < TAUSTAR: return math.inf
    s, ws = snodes(L, d)
    m = np.minimum(np.exp(s), np.exp(d + L - s))
    Etr = 2 * exp(-T) * btil(tm1) * exp(eps_of(tm1)) * float(np.sum(ws * m))
    Ilin = float(np.sum(ws * tint(s, L, d, R) * np.sinh(L - s)))
    Elin = 2 * btil(tR) * exp(-T) * Ilin / (pi * sinh(R))
    eR = eps_of(tR); kR = (exp(2 * eR) - 1 - 2 * eR) / eR ** 2
    Enl = G2(R) * kR * (2 * btil(tR) * exp(R) * exp(-T)) ** 2 * float(np.sum(ws * m ** 2 * np.sinh(L - s)))
    return SAFE * cf.m('err') * (Etr + Elin + Enl)
def direct(T, L, d, cf): return E4(T, L, d, cf)
def rotcoef(T, top, cf, grid=0):
    E = direct(T, top, 0, cf) * cf.m('rot')
    if E >= ELL: return math.inf, E
    return (1 + DELTA) * sinh(E / 2) / sinh(top), E
c3.direct = direct; c3.rotcoef = rotcoef
FINAL = dict(tND=L2, FH=True, FD=True, Ct=True, K='prof2', R=2.0)

# ---------------- at4: chain3.at with extra sensitivity hooks (identical when hooks are 1) -----------------
def at4(T, row, cf):
    G = c3  # module globals (CDEC, RC, R1, TAUSTAR may be overridden for sensitivity)
    cst, tc, wC, wE, rg = ROWS[row]
    tc = tc * cf.m('tc'); wC = wC * cf.m('wC'); cst = cst * cf.m('cst')
    ep = (cf.eps_override or eps0(rg, row)) * cf.m('eps0')
    if T < seedT(): return None
    La = sup(lambda x: c3.err(T, x, x, 0, cf) < ELL, 0.0, T) + cf.mul.get('dLa', 0.0)
    rf = sup(lambda x: c3.err(T, x + rg, La, rg, cf) < ep and T - x - rg - 1 >= cf.tND, 0.0, T) + cf.mul.get('drf', 0.0)
    if getattr(cf, 'shellK', True) and T - La < L2: return None
    if T - La / 2 - 1 < G.TAUSTAR or rf - G.RC < G.R1 or rf + ELL > La or (La - ELL) / 2 < rg: return None
    if not c3.err(T, (La - ELL) / 2 + rg, La, rg, cf) < ep: return None
    wf = max(0.5, wE)
    b1 = bandD(T - G.RC, T) * cf.m('b1')
    b2 = bandD(T - (2.0 if cf.Ct else ELL + G.RC), T) * cf.m('b2')
    K = (LF(T) * cf.m('LF') + 8 * pi * cf.m('K8'))
    Nlow = nFH(T, cf.rN); fw = (1 - wf) * nv(0, ELL) + wf * nFH(T, cf.rfh)
    coef = wf / a_s(cf.rfh); fwD = coef * b1 * cf.m('fwD')
    fw *= cf.m('fw'); fwD *= cf.m('fw'); Nlow *= cf.m('Nlow')
    e2v = cf.E2; yc = 1.5 / pi * cf.m('y')
    sC = La - 2.0 * cf.m('sCoff')
    lem = getattr(cf, 'lemma', None)
    cands = [(G.R1, 2 * pi, 0.0)] + [(s1, (2 * pi - 2 * u) * cf.m('alpha'), -u * (4 - Nlow) * cf.m('be'))
                                     for s1, u in STARTS if s1 <= rf - G.RC and s1 <= sC]
    best = None
    for s1, al, be in cands:
        dC = exp(-G.CDEC * (sC - s1))
        CA = cf.m('C') * al * dC / e2v
        CB = cf.m('C') * ((be * dC + K * (1 - dC) + b2) / e2v)
        for tau in TAUS:
            if rf + tau > La: continue
            Wt = 1.0 if tau == 0 else 0.9999 * W(tau)
            r = rf - G.RC + tau; dy = exp(-G.CDEC * (r - s1))
            YA = yc * al * dy / Wt + (1 / Wt - 1) * CA
            YB = yc * (be * dy + K * (1 - dy) + b1) / Wt + (1 / Wt - 1) * CB
            if lem is not None:
                a = lem(T, row, cf, dict(tc=tc, cst=cst, wC=wC, YA=YA, YB=YB, CA=CA, CB=CB, fw=fw, fwD=fwD, rf=rf, La=La,
                                         s1=s1, al=al, be=be, K=K, b1=b1, Wt=Wt, tau=tau, yc=yc, rg=rg))
                if a is None: continue
            else:
                A = YA + (1 + wC) * CA
                B = fw - fwD + YB + (1 + wC) * CB
                if tc * A >= 1: continue
                a = (cst + tc * B) / (1 - tc * A)
                A_ = A
            if best is None or a < best[0]:
                best = (a, dict(T=T, La=La, rf=rf, tcA=(tc * A_ if lem is None else float('nan')), s1=s1, tau=tau, rg=rg))
    return best
c3.at = at4
