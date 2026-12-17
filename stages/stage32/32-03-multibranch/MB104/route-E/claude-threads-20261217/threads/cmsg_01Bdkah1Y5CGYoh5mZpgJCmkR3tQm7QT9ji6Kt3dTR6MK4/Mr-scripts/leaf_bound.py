r"""Proved-modulo-(S1) bound on the number of clean disc ('leaf') islands at level r (sub-Mr item 3), and the chain.
For a clean leaf island I (a disc region of S minus the G_H's, cone points = m points of P, no defect, no shallow
cone point), R := r - delta(r):
  (F) funnel:  area(I) >= A_f(R - D),  D = min_q d(q, gamma) in X_I = H^2/hol(I) (core Y, one funnel, gamma = dY),
      A_f(x) = int_{|t|<l0/2} sqrt(max(0, cosh(x)^2/cosh(t)^2 - 1)) dt   (m = 1: area >= pi (cosh R - 1)).
  (C) collar:  m >= 2 E(D - 0.87),  E(x) = exp(int_0^x dv/(tanh v + alpha)),  alpha = 2 pi / l0.
Hence  #clean leaf islands <= min_x [ 2 pi a / A_f(R - x) + (2a + 4) / (2 E(x - 0.87)) ].
Island term in (II): 3 (L_r - 2) <= 3 (4 + f + that), f = #{depth < T} >= #islands holding a shallow cone point."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import hyp_rdep as H
S = H.S; log = math.log; lse = S.lse; L = H.L
l0 = 2 * L; al = 2 * math.pi / l0
def A_f(x, n=400):
    if x <= 0: return 0.0
    h = l0 / n; tot = 0.0
    for i in range(n):
        t = -l0 / 2 + (i + 0.5) * h; v = (math.cosh(x) / math.cosh(t)) ** 2 - 1
        tot += math.sqrt(v) * h if v > 0 else 0.0
    return tot
def logE(x, n=400):
    if x <= 0: return 0.0
    h = x / n; return sum(h / (math.tanh((i + 0.5) * h) + al) for i in range(n))
def leaf_coef(R):
    """min_x of [2 pi / A_f(R - x) + 1 / E(x - 0.87)]   (coefficient of a; the +4/(2E) part is O(1))"""
    best = float('inf')
    for i in range(1, 400):
        x = 0.87 + R * i / 400
        if R - x <= 0: break
        a1 = A_f(R - x)
        if a1 <= 0: continue
        best = min(best, 2 * math.pi / a1 + math.exp(-logE(x - 0.87)))
    return min(best, 2 * math.pi / max(1e-300, math.pi * (math.cosh(R) - 1)) + 1.0)   # (x large: second term <= 1)
TAB = {}
def coef(R):
    k = round(R, 1)
    if k not in TAB: TAB[k] = leaf_coef(k)
    return TAB[k]
def log_M(T, la, k=4):
    core = lse(log(k) + S.logNv(S.ch['R0']), S.log_old_bad(T, la, k)); yb = log(1 + 16 / 5) + core
    Lam = T - S.kappaT(T); rho = (Lam - L) / 2; rf = S.rho_f(T); f = log(k) + S.logNv(T)
    if rho < 5.0 or rf - rho <= L: return lse(log(1 + 10) + f, log(11) + core)
    N = int((Lam - L - rho) / H.DEL) + 2
    u = H.lin(None, N)
    g = H.lin(lambda s: 3.0 * coef(rho + s - H.DB), N)
    i1, i2 = int((rf - rho) / H.DEL), int((Lam - L - rho) / H.DEL)
    const = log(1 + 3 * H.KF + 4 + 9) + f
    return lse(lse(const, la + log(g[i1] + 2 * g[i2])), log(u[i1] + 2 * u[i2]) + yb)
def bound(cst, tc):
    T0 = S.ch['R0']
    while not S.checkT(T0): T0 += 0.01
    def best(la):
        grid = [T0 + 0.1 * i for i in range(int(60 / 0.1))]
        Tb = min(grid, key=lambda T: log_M(T, la)); return log_M(Tb, la), Tb
    lo, hi = 1.0, 400.0
    for _ in range(45):
        mid = (lo + hi) / 2
        if lse(log(cst), log(tc) + best(mid)[0]) >= mid: lo = mid
        else: hi = mid
    return lo / S.L10, best(lo)[1]
if __name__ == '__main__':
    print("A_f(x)/cosh(x) at x=5,10: %.4f %.4f ;  E rate: log E(10)/10 = %.4f (1/(1+alpha) = %.4f)"
          % (A_f(5) / math.cosh(5), A_f(10) / math.cosh(10), logE(10) / 10, 1 / (1 + al)))
    for R in (5, 9, 12, 15, 17.5):
        print("R = %4.1f: #clean leaf islands <= %.3e a  (log10 %.2f)" % (R, coef(R), math.log10(coef(R))))
    for lab, cst, tc in [("C''", 7, 5.5), ("K_near", 1, 1.5), ("C'", 11, 49 / 6)]:
        b = bound(cst, tc); print("%-7s with the proved-mod-S1 leaf bound: 10^%.2f (T*=%.1f)" % (lab, b[0], b[1]), flush=True)
