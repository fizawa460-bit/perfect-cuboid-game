r"""Independent check (no bd/bd2/rn): Lemma Y chain, closed-form fixed point per T (M affine in a), T step 0.005.
All defect-band / floor terms use the per-defect angle theta_q: pi (cone in X1) or 2pi (smooth in X1);
k_eff := sum_q theta_q / pi = k_c + 2 k_s.  Rows: k_eff = 4 (old bookkeeping), 3 (type (1,1)), 5 ((3,1)), 6 ((2,2)),
7 ((1,3) without the leg swap), 8 (every defect at 2pi; sensitivity only)."""
import sys, os, math
F = '/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4'
sys.path.insert(0, F + '/tight-scripts'); os.chdir(F + '/tight-scripts')
import shells as S, exactk as X
L = S.L; sig = S.sig; c = 1 / sig; r1 = math.asinh(1 / sig)
RC = math.acosh(1 / (math.tan(math.pi / 8) * math.tan(math.pi / 3)))
AV = math.pi * (math.cosh(L / 2) - 1)                    # least packing-disc area per vertex
def band(lo, hi, ke):                                     # sum_q area{lo <= d(.,q) < hi} <= ke*pi*(cosh hi - cosh lo)
    return ke * math.pi * (math.cosh(hi) - math.cosh(max(lo, 0.0)))
def nl(s1, s2, ke): return band(s1 - L / 2, s2 + L / 2, ke) / AV      # vertices with depth in [s1, s2)
def fp(T, cst, tc, wC, wE, ke):
    Lam = T - X.kappaT(T); rf = X.rho_f(T)
    if not (X.checkT(T) and rf + L < Lam and rf - RC >= r1): return None
    T0 = T - RC
    const_y = 3 / (2 * math.pi) * (sig * ke * math.pi * math.sinh(T0) + math.pi * nl(T0, T, ke))
    slope = lambda r: 3 / (2 * math.pi) * 2 * math.pi * math.exp(-c * (r - RC - r1))
    nv0 = ke * math.pi * (math.cosh(L + L / 2) - 1) / AV               # depth < l
    fw = nv0 + max(.5, wE) * nl(L, T, ke); fL = nl(T - L, T, ke)
    A = fw + const_y + (1 + wC) * (const_y + fL); B = slope(rf) + (1 + wC) * slope(Lam - L)
    if tc * B >= 1: return None
    return (cst + tc * A) / (1 - tc * B), B
def bound(cst=9, tc=5.5, wC=2/11, wE=6/11, ke=4):
    best = None; T = S.ch['R0']
    while T < 60:
        v = fp(T, cst, tc, wC, wE, ke)
        if v and (best is None or v[0] < best[0]): best = (v[0], T, v[1])
        T += 0.005
    return math.log10(best[0]), best[1], tc * best[2]
ROWS = [("C''", {}), ("K_near", dict(cst=3, tc=1.5, wC=0, wE=2/3)), ("C'", dict(cst=11, tc=49/6, wC=2/7, wE=26/49)),
        ("cone6", dict(cst=7, wC=6/11))]
if __name__ == '__main__':
    for ke in (4, 3, 5, 6, 7, 8):
        print("k_eff=%d  " % ke + " | ".join("%s %.3f (T*=%.2f, tc*B=%.3f)" % ((lab,) + bound(ke=ke, **kw)) for lab, kw in ROWS),
              flush=True)
