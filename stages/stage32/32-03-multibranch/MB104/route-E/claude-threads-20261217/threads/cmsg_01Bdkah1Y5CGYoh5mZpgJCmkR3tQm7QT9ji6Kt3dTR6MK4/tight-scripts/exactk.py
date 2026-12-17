# G: closed-form evaluation of the SAME transport inequalities (no gamma, no h):
#   direct(S)  = K1 int_0^S eps(t_c-u-1) cosh(S-u) du <= beta K1 e^{1-T} (S e^S + sinh S)        (eps(tau) <= 2 beta e^{-tau})
#   rotation   = 2 sinh(E^-/2) sinh S / sinh L^-,  E^- = direct(L^-) ,  max over L^- <= top = max(Lambda, 4.8969):
#                E^-/sinh L^- = beta K1 e^{1-T}(L e^L + sinh L)/sinh L is increasing in L  ->  worst L^- = top.
# The script versions bound cosh(L-u)/sinh L <= gamma e^{-u} and 2 sinh(E/2) <= h E; audit-coef3 rechecked rho_f this way
# (Simpson) and found rho_f ~ Lambda - 2.7.  Here: Lambda_cf(T) = sup{Lam: err(T, Lam) < l_min}, rho_f = sup{s: err(T, s+1) < eps0}.
import math, functools
import shells as S
L = S.L; BETA, K1 = S.BETA, S.K1; SEEDMAX = S.SEEDMAX; TAU = S.TAU; EPS0 = S.EPS0
def direct(T, s): return BETA * K1 * math.exp(1 - T) * (s * math.exp(s) + math.sinh(s))
def err(T, s, Lam):
    top = max(Lam, SEEDMAX); E = direct(T, top)
    if E >= L: return float('inf')                           # backward step must pin (E^- < l_min)
    return direct(T, s) + 2 * math.sinh(E / 2) * math.sinh(s) / math.sinh(top)
@functools.lru_cache(maxsize=None)
def Lam_cf(T):
    lo, hi = 0.0, T
    for _ in range(100):
        m = (lo + hi) / 2
        if err(T, m, m) < L: lo = m
        else: hi = m
    return lo
def kappaT(T): return T - Lam_cf(T)
@functools.lru_cache(maxsize=None)
def rho_f(T):
    Lam = Lam_cf(T); lo, hi = 0.0, T
    for _ in range(100):
        m = (lo + hi) / 2
        if err(T, m + 1, Lam) < EPS0 and T - m - 2 >= TAU: lo = m
        else: hi = m
    return lo
@functools.lru_cache(maxsize=None)
def checkT(T):
    Lam = Lam_cf(T); rho = (Lam - L) / 2
    if rho < 1: return False
    if T - Lam / 2 - 1 < TAU: return False
    return err(T, rho + 1, Lam) < EPS0
def check_monotone():
    for T in (20, 27, 30, 40):
        f = lambda x: (x * math.exp(x) + math.sinh(x)) / math.sinh(x)
        assert all(f(L + 0.01 * (i + 1)) > f(L + 0.01 * i) for i in range(4000))
if __name__ == '__main__':
    check_monotone()
    for T in (25, 27, 30, 37):
        print("T=%d  script: kappa=%.3f rho_f=%.3f (Lam-rho_f=%.3f) | closed form: kappa=%.3f rho_f=%.3f (Lam-rho_f=%.3f)" % (
            T, S.kappaT(T), S.rho_f(T), T - S.kappaT(T) - S.rho_f(T), kappaT(T), rho_f(T), Lam_cf(T) - rho_f(T)))
