"""Variant of ind.py: floor of U at T - delta, vertices of depth in [T, T + R_c - delta) counted by their cell area.
 (2pi/3) y(Omega_r) <= 2 pi a e^{-c(r - R_c - r1)} + sigma k pi sinh(T - delta) + pi N_L[T - delta, T)
                       + k pi (cosh(T + 2R_c - delta) - cosh(T - R_c))        (delta = R_c: ind.py)"""
import math, ind
S, L, RC, sig, c, r1 = ind.S, ind.L, ind.RC, ind.sig, ind.c, ind.r1
DELTA = RC
def M(T, a, cst, tc, wC, wE, k=4):
    Lam = T - ind.kappaT(T); rf = ind.rho_f(T)
    if not (ind.checkT(T) and rf + L < Lam and rf - RC >= r1): return None
    fw = k * math.exp(S.logNv(L)) + max(.5, wE) * ind.nlayer(L, T)
    fL = ind.nlayer(T - L, T); d = DELTA
    band = k * math.pi * (math.cosh(T + 2 * RC - d) - math.cosh(T - RC)) if d < RC else 0.0
    def y(r):
        return 3 / (2 * math.pi) * (2 * math.pi * a * math.exp(-c * (r - RC - r1)) + sig * k * math.pi * math.sinh(T - d)
                                    + (math.pi * ind.nlayer(T - d, T) if d > 0 else 0.0) + band)
    return fw + y(rf) + (1 + wC) * (y(Lam - L) + fL)
ind.M = M
if __name__ == '__main__':
    for d in (0.0, 0.2, 0.4, 0.6, RC):
        DELTA = d
        print("delta=%.3f  C'' %.3f (T*=%.2f)" % ((d,) + ind.bound()), flush=True)
