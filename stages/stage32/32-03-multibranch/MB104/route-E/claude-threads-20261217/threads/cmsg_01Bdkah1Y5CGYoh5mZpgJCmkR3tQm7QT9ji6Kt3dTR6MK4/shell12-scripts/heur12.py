# HEURISTIC row (not a proof): M_r <= N_P + k, N_P = #seeded link components of A_T, and N_P bounded by packing:
# the Lambda/2-neighbourhoods of distinct link components are disjoint; IF each had at least the area of an embedded
# cone-point half-ball pi (cosh(Lambda/2) - 1), then N_P <= 2 pi (a + s) / (pi (cosh(Lambda/2) - 1)).
import math, chain12 as C, shells as S
log = math.log; lse = S.lse
def log_M_h(T, la, k=4):
    Lam = T - S.kappaT(T)
    lNP = log(2) + la - log(math.cosh(Lam / 2) - 1)
    return C.log_M(T, la, logMc=lse(lNP, log(k)))
def bound(cst, tc):
    T0 = S.ch['R0']
    while not S.checkT(T0): T0 += 0.01
    def best(la):
        grid = [T0 + 0.05 * i for i in range(int((3 * la + 200) / 0.05))]
        Tb = min(grid, key=lambda T: log_M_h(T, la)); return log_M_h(Tb, la), Tb
    lo, hi = 1.0, 400.0
    for _ in range(50):
        mid = (lo + hi) / 2
        if lse(log(cst), log(tc) + best(mid)[0]) >= mid: lo = mid
        else: hi = mid
    return lo / S.L10, best(lo)[1]
for lab, cst, tc in [("C''", 7, 5.5), ("K_near", 1, 1.5), ("C'", 11, 49 / 6)]:
    b = bound(cst, tc); print("heuristic packing N_P: %-7s %.2f (T*=%.1f)" % (lab, b[0], b[1]), flush=True)
