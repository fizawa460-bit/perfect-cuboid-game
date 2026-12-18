"""[sub-rhof copy of breakdown2-scripts/audit/chainS.py]  MODE 'old' = original transport (reproduces 11.258/11.263);
MODE 'two' = two-ended depth along every transport path (rhof.py), constants beta~,K1 at the path's own min depth,
exact 2 asinh in the rotation term.  'two_nosharp' = two-ended only (beta~,K1 at tau*=5, 2x not 2asinh).
Independent re-implementation (no project imports) of the audited D_h / Lemma-B chain (audit-CX2 spec)
+ (ii') |C| <= y(Lambda-l) + f_L/2 + Lemma S start  E(s1) <= 2 pi a - u*(s1)|P|, Grönwall from s1."""
import math, sys
from uk import ustar
import rhof
MODE = "old"
pi = math.pi
L = math.acosh(1 + math.sqrt(2)); sig = math.sqrt(1 + (pi / L) ** 2); c = 1 / sig; r1 = math.asinh(c)
Rc = math.acosh(1 / (math.tan(pi / 8) * math.tan(pi / 3))); q0 = math.cosh(L / 2) - 1
EPS0, TAU, SEEDMAX, RSEED = 0.13, 5.0, 4.8969, 10.78
def Kc(e):
    rr = math.tanh(0.5); lam = 2 / (1 - rr * rr); ff = lam ** 2 * (math.exp(2 * e) - 1)
    return (((2 / rr) * (e + rr * rr / 4 * ff) + rr * ff) / 2 + e) / e - 1 + math.exp(e)
x = math.exp(-TAU); e = -0.5 * math.log(1 - 4 * x); beta = e / (2 * x); K1 = Kc(e)
seedT = RSEED + L + 2 * math.log(1 + math.exp(-RSEED))
def direct(T, s): return beta * K1 * math.exp(1 - T) * (s * math.exp(s) + math.sinh(s))
def err(T, s, La):
    top = max(La, SEEDMAX); E = direct(T, top)
    return math.inf if E >= L else direct(T, s) + 2 * math.sinh(E / 2) * math.sinh(s) / math.sinh(top)
def errA(T, s, La):   # pin an A_T anchor at distance s (Lambda)
    if MODE == "old": return err(T, s, La)
    return rhof.err2(T, s, La, 0, sharp=(MODE == "two"), asinh=(MODE == "two"))
def errV(T, s, La):   # unit disc of a vertex of depth >= T at distance s-1 (rho_f, rho)
    if MODE == "old": return err(T, s, La)
    return rhof.err2(T, s, La, 1, sharp=(MODE == "two"), asinh=(MODE == "two"))
def sup(pred, lo, hi):
    for _ in range(80):
        m = (lo + hi) / 2; lo, hi = (m, hi) if pred(m) else (lo, m)
    return lo
def Dinv(D): return 0.0 if D <= 2 * math.log(2) else 2 * math.acosh(math.exp(D / 2) / 2)
def band(lo, hi, kc=3, ks=1):
    a2 = (1 / math.tanh(lo / 2)) ** 2 * 2 * pi * (math.cosh(hi) - math.cosh(lo)) if lo > 0 else math.inf
    return ks * 2 * pi * (math.cosh(hi) - math.cosh(lo)) + kc * min(2 * pi * (math.cosh(hi) - 1) + pi, a2)
def nv(s1, s2):
    lo = Dinv(s1 - L / 2) if s1 > L / 2 else 0.0
    return band(lo, Dinv(s2 + L / 2)) / (pi * q0)
def LF(T0, kc=3, ks=1):
    t = Dinv(T0); return 2 * pi * math.sinh(t) * (ks + kc / math.tanh(t / 2))
def build_starts(lemS, grid):
    st = [(L / 2, pi * q0)]
    if lemS: st += [(s, u) for s, u in grid]
    return st
def bound(starts, half, cst=9, tc=5.5, wC=2/11, wE=6/11, T1=12.0, T2=40.0, h=0.005):
    best = (math.inf, None); T = T1
    while T < T2:
        La = sup(lambda m: errA(T, m, m) < L, 0.0, T)
        rf = sup(lambda m: errV(T, m + 1, La) < EPS0 and T - m - 2 >= TAU, 0.0, T)
        ok = not (T < seedT or T - La / 2 - 1 < TAU or rf - Rc < r1 or rf + L >= La or (La - L) / 2 < 1
                  or errV(T, (La - L) / 2 + 1, La) >= EPS0)
        if ok:
            T0 = T - Rc; r2 = La - L
            cy = 1.5 / pi * (sig * LF(T0) + pi * nv(T0, T))
            fw = nv(0.0, L) + max(0.5, wE) * nv(L, T)
            fL = (0.5 if half else 1.0) * nv(T - L, T)
            Ca = 3 * math.exp(-c * (r2 - Rc - r1)); Cb = cy + fL          # |C| <= Ca a + Cb  (plain start, no circularity)
            Nlow = nv(0.0, T)
            plain = lambda r: (2 * pi * math.exp(-c * (r - Rc - r1)), 0.0)
            cands = [plain]
            for s1, u in starts:
                assert s1 >= r1
                if rf - Rc < s1 or r2 - Rc < s1: continue                 # Grönwall only forward from s1
                cands.append(lambda r, s1=s1, u=u: ((2 * pi - u * (2 - Ca)) * math.exp(-c * (r - Rc - s1)),
                                                    -u * (4 - Cb - Nlow) * math.exp(-c * (r - Rc - s1))))
            for ad in cands:
                y1, y2 = ad(rf), ad(r2)
                A = 1.5 / pi * (y1[0] + (1 + wC) * y2[0])
                B = fw + 1.5 / pi * y1[1] + cy + (1 + wC) * (1.5 / pi * y2[1] + cy + fL)
                if tc * A < 1:
                    a = (cst + tc * B) / (1 - tc * A)
                    if a < best[0]: best = (a, (round(T, 3), La, rf, tc * A))
        T += h
    return math.log10(best[0]), best[1]
ROWS = [("C''", {}), ("K_near", dict(cst=3, tc=1.5, wC=0.0, wE=2/3)),
        ("C'", dict(cst=11, tc=49/6, wC=2/7, wE=26/49)), ("cone6", dict(cst=7, wC=6/11))]
if __name__ == '__main__':
    print("l=%.5f sigma=%.5f c=%.5f r1=%.5f Rc=%.5f beta~=%.5f K1=%.5f seedT=%.4f" % (L, sig, c, r1, Rc, beta, K1, seedT))
    grid = []
    for i in range(0, 171):
        s = 0.765 + 0.005 * i; grid.append((s, ustar(s, 200)[0] * (1 - 1e-5)))
    g2 = [(1.2393, 1.4755066988007923)]   # sub's value at its chosen s1
    best = min(grid, key=lambda su: (1 - su[1] / pi) * math.exp(c * (su[0] - r1)))
    print("best local coefficient (1-u*/pi)e^{c(s-r1)}: %.5f at s=%.3f u*=%.5f ; at s1=1.2393: %.5f" % (
        (1 - best[1] / pi) * math.exp(c * (best[0] - r1)), best[0], best[1], (1 - 1.4755067 / pi) * math.exp(c * (1.2393 - r1))))
    rows = [("(ii')+S (sub's s1,u*)", build_starts(True, g2), True), ("(ii')+S (own grid 0.005)", build_starts(True, grid), True)]
    if len(sys.argv) > 1 and sys.argv[1] == 'all': rows = [("plain+disk (audited 11.359)", build_starts(False, grid), False)] + rows
    for MODE in ("old", "two_nosharp", "two"):
        for lab, st, half in rows:
            out = []
            for rl, rk in ROWS:
                b, info = bound(st, half, **rk); out.append("%s %.4f (T*=%.2f La=%.3f rf=%.3f kT=%.3f)" % (rl, b, info[0], info[1], info[2], info[0]-info[1]))
            print("[%s] %-28s " % (MODE, lab) + " | ".join(out), flush=True)
