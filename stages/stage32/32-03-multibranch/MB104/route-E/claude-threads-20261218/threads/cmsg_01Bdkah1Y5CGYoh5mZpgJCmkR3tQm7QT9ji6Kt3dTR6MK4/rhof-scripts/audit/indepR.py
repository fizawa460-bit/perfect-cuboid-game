# Independent audit of sub-rhof Lemma R (no project imports). Pure python.
import math
pi = math.pi
ELL = math.acosh(1 + math.sqrt(2))          # l_min
SIG = math.sqrt(1 + (pi / ELL) ** 2); C = 1 / SIG; R1 = math.asinh(C)
RC = math.acosh(1 / (math.tan(pi / 8) * math.tan(pi / 3))); Q0 = math.cosh(ELL / 2) - 1
EPS0, TAUS, SEEDMAX, RSEED = 0.13, 5.0, 4.8969, 10.78
SEEDT = RSEED + ELL + 2 * math.log(1 + math.exp(-RSEED))
def Kfun(e):   # chain20 K (audited E19 20.1) ; K1 = K - 1 + e^eps
    rr = math.tanh(0.5); lam = 2 / (1 - rr * rr); ff = lam ** 2 * math.expm1(2 * e)
    return (((2 / rr) * (e + rr * rr / 4 * ff) + rr * ff) / 2 + e) / e
def epsD(D): return -0.5 * math.log1p(-4 * math.exp(-D))     # = -log tanh(delta_h/2), D = D_h
def betaK(tau):
    e = epsD(tau); return e / (2 * math.exp(-tau)), Kfun(e) - 1 + math.exp(e)
# --- error integral: J = int_0^L eps(tau(u)) cosh(L-u) du with tau(u) = max(T-u, T-d-(L-u)) - 1, eps exact (no beta)
def simpson(f, a, b, n=4000):
    h = (b - a) / n; s = f(a) + f(b)
    for i in range(1, n): s += (4 if i % 2 else 2) * f(a + i * h)
    return s * h / 3
def tau_prof(T, L, d, u): return max(T - u, T - d - (L - u)) - 1
def J_exact(T, L, d):        # exact eps along profile (tighter than lemma; used only as check)
    return simpson(lambda u: epsD(tau_prof(T, L, d, u)) * math.cosh(L - u), 0, L)
def Iquad(L, d):
    u0 = min((L + d) / 2, L)
    f = lambda u: min(math.exp(u), math.exp(d + L - u)) * math.cosh(L - u)
    return simpson(f, 0, u0) + (simpson(f, u0, L) if u0 < L else 0)
def Iclosed_d0(L): return ((L + 1) * math.exp(L) + L - math.exp(-L)) / 4
def taumin(T, L, d): return T - min((L + d) / 2, L) - 1
def D2(T, L, d):     # lemma R bound with constants at tau_min
    tm = taumin(T, L, d)
    if tm < TAUS: return math.inf
    b, K1 = betaK(tm); return 2 * b * K1 * math.exp(1 - T) * Icl(L, d)
def Icl(L, d):   # own derivation: split at u0=(L+d)/2; checked against Iquad to 1e-13
    u0 = (L + d) / 2
    if u0 >= L: return 0.5 * (L * math.exp(L) + math.sinh(L))
    v0 = L - u0
    return 0.5 * (u0 * math.exp(L) + (math.exp(2 * u0 - L) - math.exp(-L)) / 2) + math.exp(d) * 0.5 * ((math.exp(2 * v0) - 1) / 2 + v0)
def D_old(T, L):
    b, K1 = betaK(TAUS); return b * K1 * math.exp(1 - T) * (L * math.exp(L) + math.sinh(L))
def errR(T, s, La, d, two=True):
    top = max(La, SEEDMAX)
    E = D2(T, top, 0) if two else D_old(T, top)
    if E >= ELL: return math.inf
    x = math.sinh(E / 2) * math.sinh(s) / math.sinh(top)
    return (D2(T, s, d) if two else D_old(T, s)) + (2 * math.asinh(x) if two else 2 * x)
def sup(p, lo, hi, n=60):
    for _ in range(n):
        m = (lo + hi) / 2; lo, hi = (m, hi) if p(m) else (lo, m)
    return lo
def Dinv(D): return 0.0 if D <= 2 * math.log(2) else 2 * math.acosh(math.exp(D / 2) / 2)
def band(lo, hi, kc=3, ks=1):
    a2 = (1 / math.tanh(lo / 2)) ** 2 * 2 * pi * (math.cosh(hi) - math.cosh(lo)) if lo > 0 else math.inf
    return ks * 2 * pi * (math.cosh(hi) - math.cosh(lo)) + kc * min(2 * pi * (math.cosh(hi) - 1) + pi, a2)
def nv(s1, s2):
    lo = Dinv(s1 - ELL / 2) if s1 > ELL / 2 else 0.0
    return band(lo, Dinv(s2 + ELL / 2)) / (pi * Q0)
def LF(T0, kc=3, ks=1):
    t = Dinv(T0); return 2 * pi * math.sinh(t) * (ks + kc / math.tanh(t / 2))
def transport(T, two):
    La = sup(lambda m: errR(T, m, m, 0, two) < ELL, 0.0, T)
    rf = sup(lambda m: errR(T, m + 1, La, 1, two) < EPS0 and T - m - 2 >= TAUS, 0.0, T)
    ok = (T >= SEEDT and T - La / 2 - 1 >= TAUS and rf - RC >= R1 and rf + ELL < La and (La - ELL) / 2 >= 1
          and errR(T, (La - ELL) / 2 + 1, La, 1, two) < EPS0)
    return La, rf, ok
def chain(two, cst=9, tc=5.5, wC=2/11, wE=6/11, T1=12.0, T2=30.0, h=0.01, s1=1.2393, u=1.4755066988007923):
    best = (math.inf, None); T = T1
    while T < T2:
        La, rf, ok = transport(T, two)
        if ok:
            T0 = T - RC; r2 = La - ELL
            cy = 1.5 / pi * (SIG * LF(T0) + pi * nv(T0, T))
            fw = nv(0.0, ELL) + max(0.5, wE) * nv(ELL, T)
            fL = 0.5 * nv(T - ELL, T)
            Ca = 3 * math.exp(-C * (r2 - RC - R1)); Cb = cy + fL; Nlow = nv(0.0, T)
            cands = [lambda r: (2 * pi * math.exp(-C * (r - RC - R1)), 0.0)]
            if rf - RC >= s1 and r2 - RC >= s1:
                cands.append(lambda r: ((2 * pi - u * (2 - Ca)) * math.exp(-C * (r - RC - s1)),
                                        -u * (4 - Cb - Nlow) * math.exp(-C * (r - RC - s1))))
            for ad in cands:
                y1, y2 = ad(rf), ad(r2)
                A = 1.5 / pi * (y1[0] + (1 + wC) * y2[0])
                B = fw + 1.5 / pi * y1[1] + cy + (1 + wC) * (1.5 / pi * y2[1] + cy + fL)
                if tc * A < 1:
                    a = (cst + tc * B) / (1 - tc * A)
                    if a < best[0]: best = (a, (round(T, 3), La, rf))
        T += h
    return math.log10(best[0]), best[1]
