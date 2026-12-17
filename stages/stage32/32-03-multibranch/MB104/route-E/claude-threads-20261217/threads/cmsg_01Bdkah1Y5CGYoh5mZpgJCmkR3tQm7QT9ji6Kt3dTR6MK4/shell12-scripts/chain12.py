r"""Chain with identity (II) (sub-shell12.md).  Needs ../shellK-scripts (shellsK, shells -> /home/user/work/chain22.py).
For every level r:   y(r) <= sum_b w''(b) + 3 (M_r - 2),   M_r = #regions of S minus (union of G_H) containing a
P-point or a defect  [proved],  with w'' <= K''_n (shell, gap class n), K''_f = 2 (floor)  [proved].
M_r is NOT controlled (see md).  Here M_r <= Mc for all r in [rho, Lambda - l] is a HYPOTHESIS; the table gives the
bound as a function of log10 Mc, and the largest Mc for which the new bound still beats 16.81.
Renewal with constant term:  y(r) <= C + y(rho) u(r - rho),  C = K''_f f + 3 Mc  (same proof as in sub-shellK 4).
non-good <= f + y(rho_f) + 2|C|,  |C| <= y(Lambda - l) + 2 f,  y(rho) <= (1 + 16/5)(near + M_bad) (old, sub-shellK 5).
"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); SK = os.path.join(HERE, '..', 'shellK-scripts')
sys.path.insert(0, SK); os.chdir(SK)
import shellsK as K, shells as S
from renewal import make_u
from lpshell import L
log = math.log; lse = S.lse
KN2 = {2: 1.5, 3: 1.5, 4: 1.0, 5: 1.0, 6: 0.5, 7: 0.5}      # weights12.py (exact)
KF2 = 2.0
LAM2 = K.rate(KN2); U2 = make_u(KN2)
def log_M(T, la, KN=KN2, KF=KF2, U=U2, logMc=None, k=4):
    core = lse(log(k) + S.logNv(S.ch['R0']), S.log_old_bad(T, la, k))
    yb = log(1 + K.KF) + core        # start: old sub-shellK (5) bound (seedless components; (II) not used there)
    Lam = T - S.kappaT(T); rho = (Lam - L) / 2; rf = S.rho_f(T); f = log(k) + S.logNv(T)
    if rho < 5.0 or rf - rho <= L: return lse(log(1 + 10) + f, log(11) + core)
    assert rf + L < Lam and Lam - L >= rf
    d1, d2 = log(U(rf - rho)), log(U(Lam - L - rho))
    const = log(1 + 3 * KF + 4) + f
    if logMc is not None: const = lse(const, log(9) + logMc)
    return lse(const, lse(d1, log(2) + d2) + yb)
def bound(cst, tc, **kw):
    T0 = S.ch['R0']
    while not S.checkT(T0): T0 += 0.01
    def best(la):
        grid = [T0 + 0.05 * i for i in range(int((3 * la + 200) / 0.05))]
        Tb = min(grid, key=lambda T: log_M(T, la, **kw)); return log_M(Tb, la, **kw), Tb
    lo, hi = 1.0, 400.0
    for _ in range(50):
        mid = (lo + hi) / 2
        if lse(log(cst), log(tc) + best(mid)[0]) >= mid: lo = mid
        else: hi = mid
    return lo / S.L10, best(lo)[1]
if __name__ == '__main__':
    print("new rate lambda'' = %.4f (sub-shellK 0.2497, P'' c = %.4f)" % (LAM2, S.c_new))
    # reproduce sub-shellK (iv) with the same code path: old weights, no M term
    Uold = make_u(K.KN)
    print("check: old weights through this code: C'' %.2f (sub-shellK 16.81)" % bound(7, 5.5, KN=K.KN, KF=K.KF, U=Uold)[0])
    rows = [("C'' (7 + 5.5M)", 7, 5.5), ("K_near (1 + 1.5M)", 1, 1.5), ("C' (11 + 49/6 M)", 11, 49 / 6)]
    for lab, cst, tc in rows:
        b0 = bound(cst, tc)
        print("%-18s new weights, M term dropped (= Mc tiny): %.2f (T*=%.1f)" % (lab, b0[0], b0[1]))
    print("C'' with hypothesis M_r <= Mc:")
    for lm in (4, 8, 10, 12, 13, 14, 15, 16):
        print("   log10 Mc = %2d : %.2f" % (lm, bound(7, 5.5, logMc=lm * S.L10)[0]))
    lo, hi = 14.0, 15.0
    for _ in range(7):
        m = (lo + hi) / 2
        if bound(7, 5.5, logMc=m * S.L10)[0] < 16.81: lo = m
        else: hi = m
    print("break-even (new C'' = 16.81) at log10 Mc = %.2f" % lo)
