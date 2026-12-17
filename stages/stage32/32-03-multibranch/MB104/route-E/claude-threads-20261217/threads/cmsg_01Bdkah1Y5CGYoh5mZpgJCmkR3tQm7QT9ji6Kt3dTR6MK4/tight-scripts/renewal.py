# Exact worst case of the renewal inequality  (1+A) u(s) <= sum_m a_m u(s - tau'_m),  u <= 1 on [0, l)  (s = r - rho),
# with u nonincreasing.  Thresholds rounded UP to the grid (conservative since u is nonincreasing).
import math
from lpshell import taus, L
def make_u(KN, R=5.0, delta=0.002, smax=40.0):
    tau = taus(R)
    # K(t) = K_n on (tau_n, tau_{n+1}] ; jumps a at thresholds tau_{n+1}
    th = [(tau[n + 1], KN[n] - (KN[n + 1] if n < 7 else 0.0)) for n in range(2, 8)]
    A = sum(a for _, a in th); assert abs(A - KN[2]) < 1e-12
    steps = [(math.ceil(t / delta - 1e-9), a) for t, a in th]
    N = int(smax / delta); n0 = int(math.ceil(L / delta))
    u = [1.0] * (N + 1)
    for i in range(n0, N + 1):
        u[i] = min(u[i - 1], sum(a * u[i - k] for k, a in steps) / (1 + A))
    return lambda s: u[min(N, max(0, int(math.floor(s / delta))))] if s >= L else 1.0
if __name__ == "__main__":
    from shellsK import KN, LAM
    u = make_u(KN)
    for s in (2, 5, 10, 12, 15, 20):
        print("span %4.1f: u=%.4e  envelope e^{-lam(s-l)}=%.4e" % (s, u(s), math.exp(-LAM * (s - L))))
