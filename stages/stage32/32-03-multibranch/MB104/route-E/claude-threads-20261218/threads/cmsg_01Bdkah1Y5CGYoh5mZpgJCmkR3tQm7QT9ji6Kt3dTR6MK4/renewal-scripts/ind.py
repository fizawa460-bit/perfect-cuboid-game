"""Independent re-implementation of the new chain (no bd/bd2/pre): own T grid (0.02), own fixed point, own llayer.
   a <= cst + tc * M,  M = fw + y(rho_f) + (1 + wC) (y(Lam - l) + f_L),
   y(r) <= (3/2pi)[2 pi a e^{-c(r - R_c - r1)} + sigma k pi sinh(T - R_c) + pi N_L(T - R_c, T)]."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); TS = os.path.join(HERE, '..', 'tight-scripts')
sys.path.insert(0, TS); os.chdir(TS)
import shells as S, exactk as X
kappaT, rho_f, checkT = X.kappaT, X.rho_f, X.checkT
L = S.L; c = 1 / S.sig; r1 = math.asinh(1 / S.sig); sig = S.sig
RC = math.acosh(1 / (math.tan(math.pi / 8) * math.tan(math.pi / 3)))
CH2 = math.cosh(L / 2) - 1
def nlayer(s1, s2, k=4, smooth=False):          # vertices with depth in [s1, s2): disc packing, radius l/2
    lo = max(s1 - L / 2, 0.0); hi = s2 + L / 2
    return k * (math.cosh(hi) - math.cosh(lo)) / CH2 / (2 if smooth else 1)
def M(T, a, cst, tc, wC, wE, k=4, NLon=1.0, shift=RC, cc=c, pref=1.0, rr1=r1):
    Lam = T - kappaT(T); rf = rho_f(T)
    if not (checkT(T) and rf + L < Lam and rf - shift >= rr1): return None
    fw = k * math.exp(S.logNv(L)) + max(.5, wE) * nlayer(L, T)
    fL = nlayer(T - L, T)
    def y(r):
        return 3 / (2 * math.pi) * (pref * 2 * math.pi * a * math.exp(-cc * (r - shift - rr1))
                                    + sig * k * math.pi * math.sinh(T - RC) + NLon * math.pi * nlayer(T - RC, T))
    return fw + y(rf) + (1 + wC) * (y(Lam - L) + fL)
def bound(cst=9, tc=5.5, wC=2/11, wE=6/11, **kw):
    T0 = S.ch['R0']
    def best(a):
        vals = [(M(T0 + 0.02 * i, a, cst, tc, wC, wE, **kw), T0 + 0.02 * i) for i in range(2000)]
        return min(v for v in vals if v[0] is not None)
    lo, hi = 1.0, 400.0                          # in natural log of a
    for _ in range(60):
        mid = (lo + hi) / 2
        if cst + tc * best(math.exp(mid))[0] >= math.exp(mid): lo = mid
        else: hi = mid
    return lo / math.log(10), best(math.exp(lo))[1]
if __name__ == '__main__':
    print("R_c=%.4f r1=%.4f c=%.5f" % (RC, r1, c))
    rows = [("C''", dict()), ("K_near", dict(cst=3, tc=1.5, wC=0.0, wE=2/3)), ("C'", dict(cst=11, tc=49/6, wC=2/7, wE=26/49)),
            ("C'' cone6", dict(cst=7, wC=6/11))]
    for lab, kw in rows: print("%-10s %.3f (T*=%.2f)" % ((lab,) + bound(**kw)), flush=True)
    print("-- sensitivity (C''; not claims) --")
    for lab, kw in [("N_L -> 0", dict(NLon=0.0)), ("no R_c shift", dict(shift=0.0)),
                    ("P''' rate 0.4471 (1.24, r2=0.590) [cond.]", dict(cc=0.4471, pref=1.24, rr1=0.590)),
                    ("c -> 0.6 (hyp.)", dict(cc=0.6)), ("c -> 1 (hyp.)", dict(cc=1.0))]:
        print("%-42s %.3f (T*=%.2f)" % ((lab,) + bound(**kw)), flush=True)
