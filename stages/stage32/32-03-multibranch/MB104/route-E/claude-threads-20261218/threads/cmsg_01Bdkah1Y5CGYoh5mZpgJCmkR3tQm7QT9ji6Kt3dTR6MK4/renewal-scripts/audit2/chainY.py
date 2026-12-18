"""Independent re-implementation (audit-renewal2) of the Lemma-Y chain. No project modules imported.
Constants re-derived from the E19 / chain22 definitions (spec read, code written anew)."""
import math
pi = math.pi
L = math.acosh(1 + math.sqrt(2))              # l_min = edge length of {3,8} tiling
l0 = 2 * L                                     # systole
alpha = 2 * pi / l0; sigma = math.sqrt(1 + alpha**2); c = 1 / sigma
r1 = math.asinh(1 / sigma)
Rc = math.acosh(1 / (math.tan(pi / 8) * math.tan(pi / 3)))   # circumradius, equilateral triangle angle pi/4
AV = pi * (math.cosh(L / 2) - 1); CH2 = math.cosh(L / 2) - 1
EPS0 = 0.13; TAU = 5.0; SEEDMAX = 4.8969; RSEED = 10.78
# K, K1, beta (chain22 definitions)
e = 2 * math.atanh(math.exp(-TAU))
r = math.tanh(0.5); lam = 2 / (1 - r * r); f = lam**2 * (math.exp(2 * e) - 1)
K = (((2 / r) * (e + r * r / 4 * f) + r * f) / 2 + e) / e
K1 = K - 1 + math.exp(e)
beta = 1 / (1 - math.exp(-2 * TAU))
def direct(T, s): return beta * K1 * math.exp(1 - T) * (s * math.exp(s) + math.sinh(s))
def err(T, s, Lam):
    top = max(Lam, SEEDMAX); E = direct(T, top)
    if E >= L: return math.inf
    return direct(T, s) + 2 * math.sinh(E / 2) * math.sinh(s) / math.sinh(top)
def bis(pred, lo, hi):
    for _ in range(200):
        m = (lo + hi) / 2
        if pred(m): lo = m
        else: hi = m
    return lo
def Lam(T): return bis(lambda m: err(T, m, m) < L, 0.0, T)
def rhof(T, La): return bis(lambda m: err(T, m + 1, La) < EPS0 and T - m - 2 >= TAU, 0.0, T)
def lay(s1, s2, k=4):     # #vertices with depth in [s1,s2), cone-disc packing (A_V per vertex)
    return k * (math.cosh(s2 + L / 2) - math.cosh(max(s1 - L / 2, 0.0))) / CH2
def parts(T, k=4, wE=6/11, NLon=1.0, shift=None, cc=None, strict=True):
    """M(a,T) = alpha*a + beta. returns (alpha, beta, info) or None if T inadmissible"""
    shift = Rc if shift is None else shift; cc = c if cc is None else cc
    La = Lam(T); rf = rhof(T, La)
    rho = (La - L) / 2
    if T < RSEED + L: return None                           # seed segment depth >= R_seed (3.057 seeds)
    if T - La / 2 - 1 < TAU: return None                    # link path depth
    if rf - shift < r1 or rf > La: return None
    if strict:                                              # old checkT leftovers + rho_f + l < Lambda (conservative)
        if rho < 1 or err(T, rho + 1, La) >= EPS0 or rf + L >= La: return None
    T0 = T - shift
    const_y = 3 / (2 * pi) * (sigma * k * pi * math.sinh(T0) + NLon * pi * lay(T0, T, k))
    ay = lambda rr: 3 / (2 * pi) * 2 * pi * math.exp(-cc * (rr - shift - r1))
    fw = k * (math.cosh(1.5 * L) - 1) / CH2 + max(0.5, wE) * lay(L, T, k)
    fL = lay(T - L, T, k)
    return ay, const_y, fw, fL, rf, La
def bound(cst=9, tc=5.5, wC=2/11, wE=6/11, **kw):
    best = (math.inf, None)
    T = 12.0
    while T < 60:
        p = parts(T, wE=wE, **kw)
        if p:
            ay, cy, fw, fL, rf, La = p
            A = ay(rf) + (1 + wC) * ay(La - L)                       # coefficient of a in M
            B = fw + cy + (1 + wC) * (cy + fL)
            if tc * A < 1:
                astar = (cst + tc * B) / (1 - tc * A)
                if astar < best[0]: best = (astar, T)
        T += 0.005
    return math.log10(best[0]), best[1]
if __name__ == '__main__':
    print("L=%.5f sigma=%.5f c=%.5f r1=%.4f Rc=%.5f K=%.4f K1=%.4f beta=%.6f" % (L, sigma, c, r1, Rc, K, K1, beta))
    for T in (15.3, 18.7, 23.4):
        La = Lam(T); print("T=%.1f Lambda=%.3f kappa=%.3f rho_f=%.3f" % (T, La, T - La, rhof(T, La)))
    rows = [("C''", {}), ("K_near", dict(cst=3, tc=1.5, wC=0.0, wE=2/3)),
            ("C'", dict(cst=11, tc=49/6, wC=2/7, wE=26/49)), ("C'' cone6", dict(cst=7, wC=6/11))]
    for lab, kw in rows:
        b1 = bound(**kw); b2 = bound(strict=False, **kw)
        print("%-10s %.3f (T*=%.2f) | minimal T-constraints %.3f (T*=%.2f)" % (lab, b1[0], b1[1], b2[0], b2[1]))
    def fx(T, cst=9, tc=5.5, wC=2/11, wE=6/11, add=0.0):
        ay, cy, fw, fL, rf, La = parts(T, wE=wE)
        A = ay(rf) + (1 + wC) * ay(La - L); B = fw + cy + (1 + wC) * (cy + fL) + add
        return (cst + tc * B) / (1 - tc * A), tc * A
    a, tA = fx(18.73); print("C'' at T=18.73: log10 a*=%.4f, 5.5*A(T)=%.3f (<1: fixed point is a genuine bound)" % (math.log10(a), tA))
    for lab, kw in rows[:2]:
        v = min((fx(T, **{q: kw[q] for q in kw})[0], T) for T in [17.0 + 0.005 * i for i in range(4000)]
                if parts(T, wE=kw.get('wE', 6/11)) and (Lam(T) - L) / 2 >= 5 and fx(T, **kw)[1] < 1)
        print("%-8s with old restriction rho>=5: %.3f (T*=%.2f)" % (lab, math.log10(v[0]), v[1]))
    La = Lam(18.73); add = 2 * (math.cosh(rhof(18.73, La) + 1.5 * L) - 1) / CH2
    print("3-cycle P-cluster add-on 2N_v(rho_f+l)=10^%.2f -> C'' %.6f (vs %.6f)" % (math.log10(add), math.log10(fx(18.73, add=add)[0]), math.log10(a)))
    print("-- sensitivity")
    for lab, kw in [("N_L->0", dict(NLon=0.0)), ("no shift", dict(shift=0.0))]:
        print(lab, "%.3f (T*=%.2f)" % bound(**kw))
