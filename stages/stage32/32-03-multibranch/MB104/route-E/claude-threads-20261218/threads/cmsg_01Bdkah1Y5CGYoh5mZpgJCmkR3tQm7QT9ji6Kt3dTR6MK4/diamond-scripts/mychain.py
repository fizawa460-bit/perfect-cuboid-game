"""Own re-implementation of the audited D_h chain (spec: audit-CX2 / audit-S chainS), start = E(s)<=2pi a - g(s)|P|."""
import math, json, sys
pi = math.pi
L = math.acosh(1 + math.sqrt(2)); SIG = math.sqrt(1 + (pi / L) ** 2); c = 1 / SIG; r1 = math.asinh(c)
Rc = math.acosh(1 / (math.tan(pi / 8) * math.tan(pi / 3))); q0 = math.cosh(L / 2) - 1
EPS0, TAU, SEEDMAX, RSEED = 0.13, 5.0, 4.8969, 10.78
def Kc(e):
    rr = math.tanh(0.5); lam = 2 / (1 - rr * rr); ff = lam ** 2 * (math.exp(2 * e) - 1)
    return (((2 / rr) * (e + rr * rr / 4 * ff) + rr * ff) / 2 + e) / e - 1 + math.exp(e)
xx = math.exp(-TAU); ee = -0.5 * math.log(1 - 4 * xx); BETA = ee / (2 * xx); K1 = Kc(ee)
seedT = RSEED + L + 2 * math.log(1 + math.exp(-RSEED))
def drift(T, s): return BETA * K1 * math.exp(1 - T) * (s * math.exp(s) + math.sinh(s))
def err(T, s, La):
    top = max(La, SEEDMAX); E = drift(T, top)
    if E >= L: return math.inf
    return drift(T, s) + 2 * math.sinh(E / 2) * math.sinh(s) / math.sinh(top)
def bis(pred, lo, hi):
    for _ in range(80):
        m = 0.5 * (lo + hi)
        if pred(m): lo = m
        else: hi = m
    return lo
def dinv(D): return 0.0 if D <= 2 * math.log(2) else 2 * math.acosh(math.exp(D / 2) / 2)
def band(lo, hi):   # k_c=3 cone sheets (capped), k_s=1 smooth
    a2 = (1 / math.tanh(lo / 2)) ** 2 * 2 * pi * (math.cosh(hi) - math.cosh(lo)) if lo > 0 else math.inf
    return 2 * pi * (math.cosh(hi) - math.cosh(lo)) + 3 * min(2 * pi * (math.cosh(hi) - 1) + pi, a2)
def nvert(a, b):
    lo = dinv(a - L / 2) if a > L / 2 else 0.0
    return band(lo, dinv(b + L / 2)) / (pi * q0)
def LF(T0):
    t = dinv(T0); return 2 * pi * math.sinh(t) * (1 + 3 / math.tanh(t / 2))
def bound(starts, half=True, cst=9, tc=5.5, wC=2/11, wE=6/11, T1=12.0, T2=40.0, h=0.005):
    best = (math.inf, None); T = T1
    while T < T2:
        La = bis(lambda m: err(T, m, m) < L, 0.0, T)
        rf = bis(lambda m: err(T, m + 1, La) < EPS0 and T - m - 2 >= TAU, 0.0, T)
        bad = (T < seedT or T - La / 2 - 1 < TAU or rf - Rc < r1 or rf + L >= La or (La - L) / 2 < 1
               or err(T, (La - L) / 2 + 1, La) >= EPS0)
        if not bad:
            T0 = T - Rc; r2 = La - L
            cy = 1.5 / pi * (SIG * LF(T0) + pi * nvert(T0, T))
            fw = nvert(0.0, L) + max(0.5, wE) * nvert(L, T)
            fL = (0.5 if half else 1.0) * nvert(T - L, T)
            Ca = 3 * math.exp(-c * (r2 - Rc - r1)); Cb = cy + fL; Nlow = nvert(0.0, T)
            cand = [((2 * pi * math.exp(-c * (rf - Rc - r1)), 0.0), (2 * pi * math.exp(-c * (r2 - Rc - r1)), 0.0), None)]
            for s1, u in starts:
                if s1 < r1 or rf - Rc < s1 or r2 - Rc < s1: continue
                f = lambda r: ((2 * pi - u * (2 - Ca)) * math.exp(-c * (r - Rc - s1)), -u * (4 - Cb - Nlow) * math.exp(-c * (r - Rc - s1)))
                cand.append((f(rf), f(r2), s1))
            for y1, y2, s1 in cand:
                A = 1.5 / pi * (y1[0] + (1 + wC) * y2[0])
                B = fw + 1.5 / pi * y1[1] + cy + (1 + wC) * (1.5 / pi * y2[1] + cy + fL)
                if tc * A < 1:
                    a = (cst + tc * B) / (1 - tc * A)
                    if a < best[0]: best = (a, (round(T, 3), s1))
        T += h
    return math.log10(best[0]), best[1]
ROWS = [("C''", {}), ("K_near", dict(cst=3, tc=1.5, wC=0.0, wE=2/3)),
        ("C'", dict(cst=11, tc=49/6, wC=2/7, wE=26/49)), ("cone6", dict(cst=7, wC=6/11))]
def table(lab, starts, half=True):
    out = []
    for rl, rk in ROWS:
        b, info = bound(starts, half, **rk); out.append("%s %.4f (T*=%.2f s=%s)" % (rl, b, info[0], info[1]))
    print("%-34s " % lab + " | ".join(out), flush=True)
if __name__ == '__main__':
    disk = [(L / 2, pi * q0)]
    UG = [(float(k), v) for k, v in json.load(open(sys.argv[1])).items()]         # audited Lemma S grid (x0.995), data only
    KF = [(float(k), v) for k, v in json.load(open(sys.argv[2])).items()]         # own g_K incl. diamond+chain6 (x0.995)
    KO = [(float(k), v) for k, v in json.load(open(sys.argv[3])).items()] if len(sys.argv) > 3 else []
    table("check (ii')+S [11.2626]", disk + [(1.2393, 1.4755066988007923)])
    table("(ii')+S grid", disk + UG)
    if KO: table("(ii')+K as claimed (no diamond)", disk + KO)
    table("(ii')+K corrected", disk + KF)
    table("(ii')+S+K corrected [surviving]", disk + UG + KF)
