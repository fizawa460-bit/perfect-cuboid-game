# Rigorous cell bound for sup_{L in [ELL, top]} sinh(E#(L)/2)/sinh L, using that E# (sharpX majorant) is nondecreasing in L:
# on [a,b]: ratio <= sinh(E#(b)/2)/sinh(a). Adaptive split until each cell bound <= rho(top)*(1+delta).
import trf, numpy as np
from math import sinh, acosh, sqrt
ELL = acosh(1 + sqrt(2)); SAFE = 1 + 1e-6
def E(T, L): return SAFE * trf.E(T, L, 0, sharpX=True)
def safe_sup(T, top, delta=1e-4, minw=1e-7):
    rt = sinh(E(T, top) / 2) / sinh(top); target = rt * (1 + delta)
    stack = list(zip(np.linspace(ELL, top, 65)[:-1], np.linspace(ELL, top, 65)[1:])); worst = 0.0; ncell = 0
    while stack:
        a, b = stack.pop(); ub = sinh(E(T, b) / 2) / sinh(a); ncell += 1
        if ub <= target: continue
        if b - a < minw: worst = max(worst, ub); continue
        m = (a + b) / 2; stack += [(a, m), (m, b)]
    return rt, max(target, worst), ncell
if __name__ == '__main__':
    import sys
    for T, top in [(13.6579, 11.2519), (12.3086, 9.9703), (14.7005, 12.2341), (13.9548, 11.5320)]:
        rt, sb, n = safe_sup(T, top); print("T=%.4f top=%.4f rho(top)=%.6e safe_sup=%.6e ratio=%.6f cells=%d" % (T, top, rt, sb, sb / rt, n))
    bad = 0; cnt = 0
    for T in np.arange(12.3, 16.01, 0.1):
        for top in np.arange(4.9, T - 2.3, 0.25):
            rt, sb, n = safe_sup(T, top); cnt += 1
            if sb > rt * (1 + 1e-4) * (1 + 1e-12): bad += 1; print("excess", T, top, sb / rt)
    print("grid cases %d, cases where safe sup exceeds rho(top)(1+1e-4): %d" % (cnt, bad))
