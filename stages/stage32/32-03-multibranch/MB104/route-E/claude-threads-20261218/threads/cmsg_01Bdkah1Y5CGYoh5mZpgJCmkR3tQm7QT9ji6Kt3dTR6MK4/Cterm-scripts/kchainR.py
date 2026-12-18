"""[sub-Cterm] Switchable copy of rhof-scripts/chainS_rhof.py, MODE 'two', start (ii')+S with sub's (s1,u*).
Default run() reproduces the audited 10.9792 (C'' row).  Nothing here is imported from the original folder.
Switches (all default = audited chain):
  eps0, cexp (c in the exponent only), kscale (k_eff), NL, LF, fL, fw (multipliers), Cterm (multiplier of the
  |C| bound wherever it is used), Rc (kite radius in exp and T0), sfac (multiplier of the a-coefficient of the
  start), drf (+ to rho_f), rf_to_La, dLa (+ to Lambda), seed (T >= seedT), row (cst, tc, wC, wE),
  Cdist: if given, |C| <= [E(Lambda - Cdist) + hC*f_L*3/(2pi)... ] i.e. the C-centred area bound of sub-Cterm:
         |C| <= (3/2pi)*(e0/eC) * Ehat_b(Lambda - Cdist) + fLC * nv(T-l,T),   eC = excess per C (2pi/3 default)."""
import math, rhof
pi = math.pi
L = math.acosh(1 + math.sqrt(2)); SIG = math.sqrt(1 + (pi / L) ** 2); C0 = 1 / SIG; R1 = math.asinh(C0)
RC = math.acosh(1 / (math.tan(pi / 8) * math.tan(pi / 3))); q0 = math.cosh(L / 2) - 1
TAU, SEEDMAX, RSEED = 5.0, 4.8969, 10.78
seedT = RSEED + L + 2 * math.log(1 + math.exp(-RSEED))
S1, USTAR = 1.2393, 1.4755066988007923
def errA(T, s, La): return rhof.err2(T, s, La, 0, sharp=True, asinh=True)
def errV(T, s, La): return rhof.err2(T, s, La, 1, sharp=True, asinh=True)
def sup(pred, lo, hi):
    for _ in range(80):
        m = (lo + hi) / 2; lo, hi = (m, hi) if pred(m) else (lo, m)
    return lo
def Dinv(D): return 0.0 if D <= 2 * math.log(2) else 2 * math.acosh(math.exp(D / 2) / 2)
def band(lo, hi, kc=3, ks=1):
    a2 = (1 / math.tanh(lo / 2)) ** 2 * 2 * pi * (math.cosh(hi) - math.cosh(lo)) if lo > 0 else math.inf
    return ks * 2 * pi * (math.cosh(hi) - math.cosh(lo)) + kc * min(2 * pi * (math.cosh(hi) - 1) + pi, a2)
def nv(s1, s2, ksc=1.0):
    lo = Dinv(s1 - L / 2) if s1 > L / 2 else 0.0
    return ksc * band(lo, Dinv(s2 + L / 2)) / (pi * q0)
def LFf(T0, ksc=1.0):
    t = Dinv(T0); return ksc * 2 * pi * math.sinh(t) * (1 + 3 / math.tanh(t / 2))
ROWS = {"C''": {}, "K_near": dict(cst=3, tc=1.5, wC=0.0, wE=2/3), "C'": dict(cst=11, tc=49/6, wC=2/7, wE=26/49),
        "cone6": dict(cst=7, wC=6/11)}
def run(eps0=0.13, cexp=None, kscale=1.0, NL=1.0, LF=1.0, fL=1.0, fw=1.0, Cterm=1.0, Rc=None, sfac=1.0, drf=0.0,
        rf_to_La=False, dLa=0.0, seed=True, row=None, starts=((S1, USTAR),), Cdist=None, eC=2 * pi / 3, fLC=0.5,
        T1=12.0, T2=40.0, h=0.005, detail=False):
    rw = dict(cst=9, tc=5.5, wC=2/11, wE=6/11); rw.update(row or {})
    cst, tc, wC, wE = rw['cst'], rw['tc'], rw['wC'], rw['wE']
    c = C0 if cexp is None else cexp; rc = RC if Rc is None else Rc
    best = (math.inf, None, None); T = T1
    while T < T2:
        La = sup(lambda m: errA(T, m, m) < L, 0.0, T) + dLa
        rf = sup(lambda m: errV(T, m + 1, La - dLa) < eps0 and T - m - 2 >= TAU, 0.0, T) + drf
        if rf_to_La: rf = La - L
        ok = not ((seed and T < seedT) or T - La / 2 - 1 < TAU or rf - rc < R1 or rf + L > La + 1e-12
                  or (La - L) / 2 < 1 or errV(T, (La - L) / 2 + 1, La - dLa) >= eps0)
        if ok:
            T0 = T - rc; r2 = La - L
            NLv = NL * nv(T0, T, kscale); LFv = LF * LFf(T0, kscale)
            cy = 1.5 / pi * (SIG * LFv + pi * NLv)
            fwv = fw * (nv(0.0, L, kscale) + max(0.5, wE) * nv(L, T, kscale))
            fLv = fL * nv(T - L, T, kscale)
            # |C| bound (plain start): |C| <= Ca a + Cb
            if Cdist is None:
                sC = r2 - rc; kC = 1.0; fLterm = 0.5 * fLv      # (ii'): y(La-l) + f_L/2
            else:
                sC = La - Cdist; kC = (2 * pi / 3) / eC; fLterm = fLC * fLv
            Ca = Cterm * kC * 3 * math.exp(-c * (sC - R1)); Cb = Cterm * (kC * cy + fLterm)
            Nlow = nv(0.0, T, kscale)
            def plain(s):                       # Ehat_b(s)*(3/2pi) split (a-coef, const) without cy
                return (sfac * 2 * pi * math.exp(-c * (s - R1)), 0.0)
            cands = [plain]
            for s1, u in starts:
                if rf - rc < s1 or sC < s1: continue
                cands.append(lambda s, s1=s1, u=u: (sfac * (2 * pi - u * (2 - Ca)) * math.exp(-c * (s - s1)),
                                                    -sfac * u * (4 - Cb - Nlow) * math.exp(-c * (s - s1))))
            for ad in cands:
                y1, y2 = ad(rf - rc), ad(sC)
                # |C| (in M) <= kC*(3/2pi)*(Ehat(sC)) + kC*cy + fLterm   (Ehat(sC) via the same start)
                CA = Cterm * kC * 1.5 / pi * y2[0]; CB = Cterm * (kC * (1.5 / pi * y2[1] + cy) + fLterm)
                A = 1.5 / pi * y1[0] + (1 + wC) * CA
                B = fwv + 1.5 / pi * y1[1] + cy + (1 + wC) * CB
                if tc * A < 1:
                    a = (cst + tc * B) / (1 - tc * A)
                    if a < best[0]:
                        best = (a, (round(T, 3), La, rf, tc * A),
                                dict(T=T, La=La, rf=rf, A=A, B=B, fw=fwv, cy=cy, fL=fLv, y1=y1, CA=CA, CB=CB,
                                     NL=NLv, LF=LFv, tcA=tc * A, sC=sC))
        T += h
    if detail: return math.log10(best[0]), best[1], best[2]
    return math.log10(best[0]), best[1]
if __name__ == '__main__':
    for k, rw in ROWS.items():
        b, inf = run(row=rw); print("%-7s %.4f  T*=%.3f La=%.3f rf=%.3f tcA=%.3f" % (k, b, *inf))
