r"""Seedless-shell recursion on top of the fixed-floor count (sub-coef2).  Needs /home/user/work/chain22.py.
Omega_r := {vertices v: depth(v) >= T, d(v, P) >= r},  P = anchors of A_T in linked components that contain a seed pair.
(1) non-good <= #{depth < T} + |Omega_{rho_f}|      (final transport from a pinned anchor reaches distance rho_f(T) ~ Lambda - 3)
(2) |Omega_r| <= K_GB * |outer boundary of Omega_r|, outer boundary in {depth in [T-l,T)} u (Omega_{r-l} \ Omega_r)
    =>  x_k <= q (x_{k-1} + f),  q = K_GB/(K_GB+1),  x_k = |Omega_{rho + k l}|,  f = #{depth < T}
(3) x_0 = |Omega_rho| <= old fixed-floor non-good count (coefficient 1/2, seedless SD).
"""
import math, sys
src = open('/home/user/work/chain22.py').read(); head = src[:src.index('L10 = log(10)')]
g = {}; exec(compile(head.replace('EPS0 = 0.2\n', 'EPS0 = 0.13\n'), 'm', 'exec'), g)
ch = g['chain'](); L10 = math.log(10); lse = g['lse']; logNv = g['logNv']; log = math.log
L = g['L']; al = g['ALPHA']; sig = math.sqrt(1 + al * al); c_new = 1 / sig; r1 = math.asinh(1 / sig)
BETA, K1, GAMMA, HFAC, A_V = g['BETA'], g['K1'], g['GAMMA'], g['HFAC'], g['A_V']
EPS0 = 0.13; TAU = g['TAU_STAR']; SEEDMAX = g['SEED_MAX']

def kappaT(T): return 1 + log(BETA * K1 / L) + log((1 + HFAC * GAMMA) * T + 0.5)

def err(T, s):
    """transport error at distance s from a pinned anchor of depth >= T (direct + rotation), as in fixedT.checkT"""
    Lam = T - kappaT(T); Lm = max(Lam, SEEDMAX)
    return BETA * K1 * (s + 0.5) * math.exp(1 + s - T) + HFAC * BETA * GAMMA * K1 * Lm * math.exp(1 + s - T)

def checkT(T):   # identical to coef2-scripts/fixedT.py
    kap = kappaT(T); Lam = T - kap; rho = (Lam - L) / 2
    if rho < 1: return False
    Lm = max(Lam, SEEDMAX)
    D = BETA * K1 * (Lam + 0.5) * math.exp(1 + Lam - T) + HFAC * BETA * GAMMA * K1 * Lm * math.exp(1 + Lam - T)
    if D >= L: return False
    if T - Lam / 2 - 1 < TAU: return False
    return err(T, rho + 1) < EPS0

def rho_f(T):
    """largest r with: err(T, r+1) < eps0 (unit disc of x) and path 1-neighbourhood depth T - r - 2 >= tau*"""
    lo, hi = 0.0, T
    for _ in range(100):
        m = (lo + hi) / 2
        if err(T, m + 1) < EPS0 and T - m - 2 >= TAU: lo = m
        else: hi = m
    return lo

def log_old_bad(T, la, k=4, c=c_new):
    """fixedT: k N_v(T + l/2) + [sigma k 2pi sinh T + 2 pi a e^{-(r - r1) sigma^-1}]/A_V,  r = rho - l/2"""
    r = (T - kappaT(T)) / 2 - L
    near = log(k) + logNv(T + L / 2)
    flo = log(sig * k * 2 * math.pi / A_V) + g['lsinh'](T)
    area = log(2 * math.pi) + la - log(A_V) - c * (r - r1)
    return lse(lse(near, area), flo)

def log_M(T, la, KGB=10.0, SD=11, k=4, shells=True, cont=False):
    """log of the non-good count M(T).  shells=False reproduces SD * old_bad (sub-coef2)."""
    base = log(SD) + lse(log(k) + logNv(ch['R0']), log_old_bad(T, la, k))
    if not shells: return base
    rho = (T - kappaT(T) - L) / 2
    span = rho_f(T) - rho
    nst = span / L if cont else math.floor(span / L)      # cont=True: heuristic continuous version (not used for claims)
    q = KGB / (KGB + 1)
    f = log(k) + logNv(T)                                  # #{depth < T}
    return lse(log(1 + KGB) + f, nst * log(q) + base)

def bound(const, thm_c, **kw):
    T0 = ch['R0']
    while not checkT(T0): T0 += 0.01
    def best(la):
        lo, hi = T0, T0 + 3 * la + 200; gg = (math.sqrt(5) - 1) / 2
        fT = lambda T: log_M(T, la, **kw)
        # coarse grid then golden section (floor() makes it piecewise)
        grid = [T0 + 0.05 * i for i in range(int((hi - T0) / 0.05))]
        Tb = min(grid, key=fT)
        return fT(Tb), Tb
    def rhs(la): return lse(log(const), log(thm_c) + best(la)[0])
    lo, hi = 1.0, 400.0
    for _ in range(50):
        mid = (lo + hi) / 2
        if rhs(mid) >= mid: lo = mid
        else: hi = mid
    return lo / L10, best(lo)[1]

if __name__ == '__main__':
    T0 = ch['R0']
    while not checkT(T0): T0 += 0.01
    assert all(checkT(T0 + 0.5 * i) for i in range(400))
    for T in (20, 30, 40, 50, 60):
        print("T=%d kappa_T=%.3f Lambda=%.2f rho=%.2f rho_f=%.2f shells=%d  depth floor on transport path=%.2f" %
              (T, kappaT(T), T - kappaT(T), (T - kappaT(T) - L) / 2, rho_f(T), math.floor((rho_f(T) - (T - kappaT(T) - L) / 2) / L), T - rho_f(T) - 2))
    print("decay rate per unit distance: K=10 %.4f, K=29/3 %.4f ; P'' rate c = %.4f" % (log(1.1) / L, log(1 + 3 / 29) / L, c_new))
    rows = [("C'' (7 + 5.5M) unconditional", 7, 5.5), ("K_near (1 + 1.5M)", 1, 1.5), ("C' (11 + 49/6 M)", 11, 49 / 6)]
    for lab, cst, tc in rows:
        old = bound(cst, tc, shells=False)
        new = bound(cst, tc)
        newS = bound(cst, tc, KGB=29 / 3, SD=32 / 3)
        print("%-30s old(sub-coef2) %.2f | shells K=10: %.2f (T*=%.1f) | with (S) K=29/3, 32/3: %.2f" % (lab, old[0], new[0], new[1], newS[0]))
    print("hypothetical K (rate log(1+1/K)/l):", ["K=%g: %.2f" % (Kg, bound(7, 5.5, KGB=Kg)[0]) for Kg in (5, 3, 2, 1, 0.5)])
