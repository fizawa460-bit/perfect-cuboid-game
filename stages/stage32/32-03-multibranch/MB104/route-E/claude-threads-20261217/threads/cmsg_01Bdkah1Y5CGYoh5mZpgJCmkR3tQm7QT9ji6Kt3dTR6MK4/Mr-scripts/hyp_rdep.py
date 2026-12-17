r"""What-if table (NOT a proof): chain of sub-shell12 with the island term replaced by an r-DEPENDENT hypothesis
    H_L(gamma):  3 (L_r - 2) <= 3 (4 + f + a exp(-gamma (r - dbar))),   dbar = 0.27 >= delta(r) for r >= 5,
L_r = number of disc ('leaf') islands (sub-Mr item 1), f = #{depth < T} (islands holding a shallow cone point).
Renewal with forcing:  (1 + A) y(s) <= C(s) + sum_m a_m y(s - tau'_m)  (pure algebra from sub-shellK (4) + (II)),
whose solution is bounded by the LINEAR recursion (no min): y <= Y0 u_lin(s) + G[C](s)  (monotone induction).
'area per island >= 2 pi e^{gamma R}' gives exactly this with gamma = growth rate of island area."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'shell12-scripts')); sys.path.insert(0, os.path.join(HERE, '..', 'shellK-scripts'))
os.chdir(os.path.join(HERE, '..', 'shellK-scripts'))
import chain12 as C12
S = C12.S; log = math.log; lse = S.lse
from lpshell import taus, L
KN = C12.KN2; KF = C12.KF2; DB = 0.27
tau = taus(5.0); th = [(tau[n + 1], KN[n] - (KN[n + 1] if n < 7 else 0.0)) for n in range(2, 8)]
A = sum(a for _, a in th); DEL = 0.01; steps = [(math.ceil(t / DEL - 1e-9), a) for t, a in th]; n0 = int(math.ceil(L / DEL))
def lin(force, N):
    """linear recursion on grid, y = 0 on [0,l) (forced part) or force=None: y = 1 on [0,l) (initial part)"""
    y = [0.0 if force else 1.0] * (N + 1)
    for i in range(n0, N + 1):
        y[i] = (sum(a * y[i - k] for k, a in steps) + (force(i * DEL) if force else 0.0)) / (1 + A)
    return y
def log_M(T, la, gam, k=4):
    core = lse(log(k) + S.logNv(S.ch['R0']), S.log_old_bad(T, la, k)); yb = log(1 + 16 / 5) + core
    Lam = T - S.kappaT(T); rho = (Lam - L) / 2; rf = S.rho_f(T); f = log(k) + S.logNv(T)
    if rho < 5.0 or rf - rho <= L: return lse(log(1 + 10) + f, log(11) + core)
    N = int((Lam - L - rho) / DEL) + 2
    u = lin(None, N)
    # forcing in units of a (log-scale handled by scaling): C(s) = 3 a exp(-gam (rho + s - DB))
    g = lin(lambda s: 3.0 * math.exp(-gam * (rho + s - DB)), N)
    i1, i2 = int((rf - rho) / DEL), int((Lam - L - rho) / DEL)
    const = log(1 + 3 * KF + 4 + 9) + f + log(1 + 1e-9)          # K_f f, 5f, and 3(4 + f) per level (3f absorbed: 9f)
    forced = la + log(g[i1] + 2 * g[i2])
    return lse(lse(const, forced), log(u[i1] + 2 * u[i2]) + yb)
def bound(cst, tc, gam):
    T0 = S.ch['R0']
    while not S.checkT(T0): T0 += 0.01
    def best(la):
        grid = [T0 + 0.1 * i for i in range(int(60 / 0.1))]
        Tb = min(grid, key=lambda T: log_M(T, la, gam)); return log_M(Tb, la, gam), Tb
    lo, hi = 1.0, 400.0
    for _ in range(45):
        mid = (lo + hi) / 2
        if lse(log(cst), log(tc) + best(mid)[0]) >= mid: lo = mid
        else: hi = mid
    return lo / S.L10, best(lo)[1]
if __name__ == '__main__':
    print("linear-recursion check: initial-part u(5) =", round(lin(None, 600)[500], 5), " (make_u with min:", C12.U2(5.0), ")")
    for gam in (0.25, 0.30, 0.327, 0.36, 0.40, 0.4375, 0.5, 0.7, 1.0):
        b = bound(7, 5.5, gam); print("H_L(gamma=%.4f): C'' bound 10^%.2f (T*=%.1f)" % (gam, b[0], b[1]), flush=True)
