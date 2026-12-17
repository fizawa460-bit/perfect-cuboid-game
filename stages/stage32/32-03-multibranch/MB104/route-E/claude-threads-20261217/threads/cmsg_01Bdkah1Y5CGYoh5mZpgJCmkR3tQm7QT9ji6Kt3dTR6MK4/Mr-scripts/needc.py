# How small must the constant c be in an a-proportional island bound  M_r <= c*a + 4  (all r in [rho, Lambda-l])
# for the chain of sub-shell12 to improve on the audited 16.81?   (sensitivity only; uses chain12 unchanged)
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'shell12-scripts'))
import chain12 as C
S = C.S; log = math.log; lse = S.lse
def log_M_c(T, la, lc):
    return C.log_M(T, la, logMc=lse(lc + la, log(4)))
def bound(cst, tc, lc):
    T0 = S.ch['R0']
    while not S.checkT(T0): T0 += 0.01
    def best(la):
        grid = [T0 + 0.05 * i for i in range(int((3 * la + 200) / 0.05))]
        Tb = min(grid, key=lambda T: log_M_c(T, la, lc)); return log_M_c(Tb, la, lc), Tb
    lo, hi = 1.0, 400.0
    for _ in range(50):
        mid = (lo + hi) / 2
        if lse(log(cst), log(tc) + best(mid)[0]) >= mid: lo = mid
        else: hi = mid
    return lo / S.L10, best(lo)[1]
if __name__ == '__main__':
    for l10c in (0, -0.5, -1, -1.5, -1.87, -2, -2.5, -3, -4, -5, -6):
        b = bound(7, 5.5, l10c * S.L10)
        print("M_r <= 10^%5.2f a + 4 :  C'' bound 10^%.2f  (T*=%.1f)" % (l10c, b[0], b[1]), flush=True)
