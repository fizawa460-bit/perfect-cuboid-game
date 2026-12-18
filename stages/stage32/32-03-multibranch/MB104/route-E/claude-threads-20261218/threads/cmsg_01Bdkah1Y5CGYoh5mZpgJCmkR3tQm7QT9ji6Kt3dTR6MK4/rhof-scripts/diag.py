"""Diagnostics for sub-rhof: Lambda, rho_f, kappa_T at fixed T (old vs two-ended); monotonicity of sinh(E(L)/2)/sinh L;
which side-conditions bind."""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rhof
L = rhof.L_; EPS0 = 0.13
def Kc(e): return rhof.Kconst(e)
x = math.exp(-5); e = -0.5 * math.log(1 - 4 * x); beta = e / (2 * x); K1 = Kc(e)
def direct(T, s): return beta * K1 * math.exp(1 - T) * (s * math.exp(s) + math.sinh(s))
def err_old(T, s, La):
    top = max(La, rhof.SEEDMAX); E = direct(T, top)
    return math.inf if E >= L else direct(T, s) + 2 * math.sinh(E / 2) * math.sinh(s) / math.sinh(top)
def sup(p, lo, hi):
    for _ in range(80):
        m = (lo + hi) / 2; lo, hi = (m, hi) if p(m) else (lo, m)
    return lo
print("T     | old: La  rf  kT  La-rf | two: La  rf  kT  La-rf | two tau_min(La path, rf path)  ball T-rf-2")
for T in (14.3, 17.48, 18.12, 18.24, 20, 25, 37):
    La0 = sup(lambda m: err_old(T, m, m) < L, 0, T); rf0 = sup(lambda m: err_old(T, m + 1, La0) < EPS0 and T - m - 2 >= 5, 0, T)
    La1 = sup(lambda m: rhof.err2(T, m, m, 0) < L, 0, T); rf1 = sup(lambda m: rhof.err2(T, m + 1, La1, 1) < EPS0, 0, T)
    print("%5.2f | %6.3f %6.3f %5.3f %5.3f | %6.3f %6.3f %5.3f %5.3f | %6.2f %6.2f  %5.2f" % (T, La0, rf0, T - La0, La0 - rf0, La1, rf1, T - La1, La1 - rf1,
          rhof.taumin(T, La1, 0), rhof.taumin(T, rf1 + 1, 1), T - rf1 - 2))
# monotonicity of g(Lm) = sinh(E(Lm)/2)/sinh(Lm) on [0.3, T] (E with sharp per-path constants), grid 0.001
bad = 0
for T in [12.3 + 0.25 * i for i in range(120)]:
    prev = 0.0; Lm = 0.3
    while Lm <= T:
        E = rhof.direct2(T, Lm, 0)
        if E == math.inf: break
        g = math.sinh(E / 2) / math.sinh(Lm)
        if g < prev: bad += 1
        prev = g; Lm += 0.001
print("monotonicity violations of sinh(E/2)/sinh L (T in [12.3,42], L grid 0.001):", bad)
# split of the gain at T=17.48: two-ended direct only vs rotation only
