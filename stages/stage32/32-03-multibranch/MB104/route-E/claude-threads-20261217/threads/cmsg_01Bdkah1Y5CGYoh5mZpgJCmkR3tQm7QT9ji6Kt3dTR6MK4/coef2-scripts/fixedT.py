"""Fixed-floor counting (coefficient 1/2).  Builds on chain22 (eps0=0.13) + comb.py conventions (P'' c=1/sigma, seedless 19).
bad(T) = {depth < T + l/2}  u  {depth >= T, d(x, A_T) >= rho_T},  rho_T = (T - kappa_T - l)/2,  A_T = anchors of depth >= T.
area(V_r) <= sigma*L_F + 2 pi a e^{-(r - r1)/sigma},  L_F = k*2pi sinh T (floor = level set depth=T).
"""
import math, sys
sys.path.insert(0, '/home/user/work')
src = open('/home/user/work/chain22.py').read(); head = src[:src.index('L10 = log(10)')]
g = {}; exec(compile(head.replace('EPS0 = 0.2\n', 'EPS0 = 0.13\n'), 'm', 'exec'), g)
ch = g['chain'](); L10 = math.log(10); lse = g['lse']; logNv = g['logNv']; log = math.log
L = g['L']; al = g['ALPHA']; sig = math.sqrt(1 + al * al); c_new = 1 / sig; r1 = math.asinh(1 / sig)
BETA, K1, GAMMA, HFAC, A_V = g['BETA'], g['K1'], g['GAMMA'], g['HFAC'], g['A_V']
EPS0 = 0.13

def kappaT(T):
    # beta K1 e^{1-kappa} [(1+h gamma) T + 1/2] = l_min
    return 1 + log(BETA * K1 / L) + log((1 + HFAC * GAMMA) * T + 0.5)

def checkT(T):
    """pinning check for every link length < Lam with source depth >= T, and eps0 test for final transport s < rho."""
    kap = kappaT(T); Lam = T - kap; rho = (Lam - L) / 2
    if rho < 1: return False
    # link: direct + rotation (L- <= max(Lam, seed 4.8969))
    Lm = max(Lam, g['SEED_MAX'])
    D = BETA * K1 * (Lam + 0.5) * math.exp(1 + Lam - T) + HFAC * BETA * GAMMA * K1 * Lm * math.exp(1 + Lam - T)
    if D >= L: return False
    # path depth floor tau* (geodesic between two depth>=T points of length < Lam): >= T - Lam/2 - 1
    if T - Lam / 2 - 1 < g['TAU_STAR']: return False
    # final transport to the unit disc around x: path length <= rho + 1 from c (depth >= T)
    s = rho + 1
    e = BETA * K1 * (s + 0.5) * math.exp(1 + s - T) + HFAC * BETA * GAMMA * K1 * Lm * math.exp(1 + s - T)
    return e < EPS0

def lu_fixed(la, k=4, c=c_new, floor_on=True, pref=None):
    lpref = log(2 * math.pi) + la if pref is None else pref
    T = ch['R0']
    while not (checkT(T) and (T - kappaT(T)) / 2 - L >= r1): T += 0.01
    def f(T):
        r = (T - kappaT(T)) / 2 - L          # rho - l/2
        near = log(k) + logNv(T + L / 2)
        flo = log(sig * k * 2 * math.pi / A_V) + g["lsinh"](T)
        area = lpref - log(A_V) - c * (r - r1)
        v = lse(near, area)
        return lse(v, flo) if floor_on else v
    lo, hi = T, T + 3 * la + 200; gg = (math.sqrt(5) - 1) / 2
    for _ in range(200):
        m1 = hi - gg * (hi - lo); m2 = lo + gg * (hi - lo)
        if f(m1) < f(m2): hi = m2
        else: lo = m1
    # verify checkT on the optimum region
    assert checkT(lo), lo
    return min(f(lo), f(T)), lo

def bound(const, thm_c, seedless=19, **kw):
    lnear = log(4) + logNv(ch['R0'])
    def rhs(la): return lse(log(const), log(thm_c * seedless) + lse(lnear, lu_fixed(la, **kw)[0]))
    lo, hi = 1.0, 5000.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if rhs(mid) >= mid: lo = mid
        else: hi = mid
    return lo / L10, lu_fixed(lo, **kw)[1]

if __name__ == '__main__':
    print("sigma=%.4f c=%.4f r1=%.4f; kappa_T(50)=%.3f kappa_T(100)=%.3f (old kappa(100)=%.3f)" % (sig, c_new, r1, kappaT(50), kappaT(100), g['kappa'](100)))
    Tmin = ch['R0']
    while not checkT(Tmin): Tmin += 0.01
    print("smallest T passing all checks: %.2f" % Tmin)
    # check monotone validity up to large T
    assert all(checkT(Tmin + 0.5 * i) for i in range(4000))
    for lab, cst, tc in [("H={id} (K_near)", 1, 1.5), ("H={id,tau}", 3, 3.5), ("H=A3", 5, 25 / 6), ("H=S3 (C')", 11, 49 / 6)]:
        b, T = bound(cst, tc)
        b0, _ = bound(cst, tc, floor_on=False)
        print("%-16s coef 1/2 fixed floor: log10 a <= %.2f (T*=%.1f; without floor term %.2f)" % (lab, b, T, b0))
    print("exponent: old 3/(3+c)=%.4f  new 2/(2+c)=%.4f" % (3 / (3 + c_new), 2 / (2 + c_new)))
    for sd in (19, 1):
        print("seedless %d: S3 %.2f, id %.2f" % (sd, bound(11, 49 / 6, seedless=sd)[0], bound(1, 1.5, seedless=sd)[0]))
