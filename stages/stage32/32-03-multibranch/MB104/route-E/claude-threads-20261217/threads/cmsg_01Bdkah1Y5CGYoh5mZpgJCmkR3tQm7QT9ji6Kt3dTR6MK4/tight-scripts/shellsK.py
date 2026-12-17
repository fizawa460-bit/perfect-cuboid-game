r"""Chain with the y-count shell recursion (sub-shellK.md).  Needs /home/user/work/chain22.py (via shells.py).
y(r) := #smooth - #cone in Omega_r.  For rho+l <= r <= rho_f (< Lambda - l):
   y(r) <= sum_n a_n (y(r - tau'_n) - y(r)) + K_f f      (shell weights K_n by gap class, floor weight K_f)
=> y(rho_f) <= K_f f + y(rho) exp(-lam (rho_f - rho - l)),   Phi(lam) = sum_n K_n (e^{lam tau_{n+1}} - e^{lam tau_n}) = 1
   |Omega_{rho_f}| <= 3 y(rho_f) + 4 f,   y(rho) <= |Omega_rho| <= old count (SD * old_bad).
"""
import math, sys
import shells as S
from lpshell import taus, L
log = math.log; lse = S.lse
KN = {2: 14/5, 3: 12/5, 4: 2.0, 5: 8/5, 6: 6/5, 7: 4/5}     # exact, verify_y.py
KF = 16/5
def rate(KN, R=5.0):
    tau = taus(R)
    phi = lambda lam: sum(KN[n] * (math.exp(lam * tau[n + 1]) - math.exp(lam * tau[n])) for n in range(2, 8))
    lo, hi = 0.0, 5.0
    for _ in range(100):
        m = (lo + hi) / 2
        if phi(m) <= 1: lo = m
        else: hi = m
    return lo
LAM = rate(KN)
from renewal import make_u
U = make_u(KN)
def log_M(T, la, SD=11, SDY=None, k=4, lam=LAM, KF=KF, conv=3.0, efac=4.0, refined=False, useU=False):
    core = lse(log(k) + S.logNv(S.ch['R0']), S.log_old_bad(T, la, k))
    base = log(SD) + core                       # |Omega_rho| <= SD * (near + M_bad)   (sub-coef3 (4))
    ybase = log(SDY) + core if SDY else base    # y(Omega_rho) <= (1 + K_f) * (near + M_bad)  (sub-shellK (5))
    Lam = T - S.kappaT(T); rho = (Lam - L) / 2; rf = S.rho_f(T)
    f = log(k) + S.logNv(T)
    if rho < 5.0 or rf - rho <= L: return lse(log(1 + 10) + f, base)          # no shells: old count
    assert rf + L < Lam, (T, rf, Lam)
    # non-good <= f + |Omega_rho_f| <= f + conv*(KF f + y(rho) e^{-lam(span-l)}) + efac f
    a3 = lse(log(1 + conv * KF + efac) + f, log(conv) - lam * (rf - rho - L) + ybase)
    if not refined: return a3
    # refined conversion: |Omega_rf| = y(rf) + 2|C|,  |C| <= y(Lambda - l) + 2f  (cones have d_P >= Lambda)
    assert Lam - L >= rf
    if useU: d1, d2 = log(U(rf - rho)), log(U(Lam - L - rho))           # exact renewal worst case (renewal.py)
    else: d1, d2 = -lam * (rf - rho - L), -lam * (Lam - 2 * L - rho)    # exponential envelope
    a2 = lse(log(1 + 3 * KF + 4) + f, lse(d1, log(2) + d2) + ybase)
    return min(a3, a2)
def bound(const, thm_c, **kw):
    T0 = S.ch['R0']
    while not S.checkT(T0): T0 += 0.01
    def best(la):
        grid = [T0 + 0.05 * i for i in range(int((3 * la + 200) / 0.05))]
        fT = lambda T: log_M(T, la, **kw)
        Tb = min(grid, key=fT); return fT(Tb), Tb
    rhs = lambda la: lse(log(const), log(thm_c) + best(la)[0])
    lo, hi = 1.0, 400.0
    for _ in range(50):
        mid = (lo + hi) / 2
        if rhs(mid) >= mid: lo = mid
        else: hi = mid
    return lo / S.L10, best(lo)[1]
if __name__ == '__main__':
    print("tau_n:", {n: round(v, 4) for n, v in taus(5.0).items()})
    print("rate lambda = %.5f (old K=10: %.5f, P'' c = %.4f); equivalent one-step K = %.3f"
          % (LAM, log(1.1) / L, S.c_new, 1 / (math.exp(LAM * L) - 1)))
    for T in (30, 37, 45):
        Lam = T - S.kappaT(T); rho = (Lam - L) / 2
        print("T=%d rho=%.2f rho_f=%.2f Lambda=%.2f  decay factor e^{-lam(span-l)}=%.2e (old q^n=%.2e)" %
              (T, rho, S.rho_f(T), Lam, math.exp(-LAM * (S.rho_f(T) - rho - L)), (10 / 11) ** math.floor((S.rho_f(T) - rho) / L)))
    rows = [("C'' (7 + 5.5M) unconditional", 7, 5.5), ("K_near (1 + 1.5M)", 1, 1.5), ("C' (11 + 49/6 M)", 11, 49 / 6)]
    for lab, cst, tc in rows:
        b = bound(cst, tc); b2 = bound(cst, tc, SDY=1 + KF); b3 = bound(cst, tc, SDY=1 + KF, refined=True)
        b4 = bound(cst, tc, SDY=1 + KF, refined=True, useU=True)
        print("%-30s (i) y(rho)<=|Omega_rho|, 3y: %.2f | (ii) y(rho)<=(1+K_f)(..): %.2f | (iii) + y+2|C|: %.2f | (iv) + exact renewal: %.2f (T*=%.1f)"
              % (lab, b[0], b2[0], b3[0], b4[0], b4[1]), flush=True)
