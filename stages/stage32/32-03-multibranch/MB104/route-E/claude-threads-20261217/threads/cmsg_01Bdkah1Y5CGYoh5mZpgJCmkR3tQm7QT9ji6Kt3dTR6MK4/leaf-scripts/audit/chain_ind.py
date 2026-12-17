# Independent recomputation of sub-leaf's chain rows, built on the audited indep.py (audit-tight) pieces.
import math, sys, importlib.util
spec = importlib.util.spec_from_file_location('indep', '/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4/tight-scripts/audit/indep.py')
I = importlib.util.module_from_spec(spec); spec.loader.exec_module(I)
L, lay, geo, TA = I.L, I.lay, I.geo, I.TA
al = 2*math.pi/(2*L)
gd = lambda x: 2*math.atan(math.tanh(x/2))
def bis(f, lo, hi):
    for _ in range(200):
        m = (lo+hi)/2
        if f(m) > 0: hi = m
        else: lo = m
    return hi
US = {k: bis(lambda u: 2*gd(min(u, L))*math.cosh(u) - k*L, 1e-9, 10) for k in range(2, 6)}   # coast <= k edges
TS = bis(lambda t: math.cosh(t) + al*math.sinh(t) - 2, 0, 2); Q = 2 - math.cosh(TS)
DEL_MAX = max(I.bis(lambda r: True, 0, 0) for _ in [0]) if False else None
def delta(r): return r - math.acosh(math.cosh(r)/math.cosh(L/2))
DL = max(delta(5 + 0.01*i) for i in range(5000)); DL = math.ceil(DL*1e4)/1e4
def logE(x): return 0.0 if x <= 0 else (al*x - math.log(al*math.cosh(x) + math.sinh(x)) + math.log(al))/(al*al - 1)
K2 = {2: 1.5, 3: 1.5, 4: 1.0, 5: 1.0, 6: 0.5, 7: 0.5, 8: 0.0}
def make(KN, d):
    an = {n: KN[n]-KN[n+1] for n in range(2, 8)}; A = sum(an.values())
    steps = [(math.ceil(TA[n+1]/d - 1e-9), a) for n, a in an.items() if a > 0]
    return an, A, steps
def solve(force, N, d, A, steps, init):
    n0 = math.ceil(L/d); y = [init]*(N+1)
    for i in range(n0, N+1): y[i] = (sum(a*y[i-k] for k, a in steps) + (force(i*d) if force else 0.0))/(1+A)
    return y
def Mw(a, T, KN, island=True, wC=2/11, E=6/11, d=0.005):
    Lam, rho, rf, ok = geo(round(T, 6), True)
    if not ok or rho < 5 or rf - rho <= L or rf + L >= Lam: return None
    fw = lay(0, L) + E*lay(L, T)
    an_old = {n: I.KN[n]-I.KN[n+1] for n in range(2, 8)}
    Fold = sum(an_old[n]*lay(T - TA[n+1], T) for n in range(2, 8))/2
    an, A, steps = make(KN, d)
    Fnew = sum(an[n]*lay(T - TA[n+1], T) for n in range(2, 8))/2
    fL = lay(T - L, T)
    area = 2*math.pi*a*math.exp(-I.c*(rho - L/2 - I.r1))
    NV = lay(T, T + L/2)/2 + (area + I.sig*I.k*math.pi*math.sinh(T))/(2*I.AV)
    y0 = (1 + I.KF)*NV + Fold
    C0 = Fnew + (3*(2 + lay(T - DL, T)) if island else 0.0)
    N = int((Lam - L - rho)/d) + 2
    def fI(s):
        r = rho + s
        return (2*a + 4)*sum(0.5*Q/(2*math.exp(logE(r - DL - US[k] - TS))) for k in range(2, 6))
    def tot(force): return solve(force, N, d, A, steps, 0.0)
    u = solve(None, N, d, A, steps, 1.0); g = tot(lambda s: 1.0); gi = tot(fI) if island else [0.0]*(N+1)
    def at(s): i = int(s/d); return y0*u[i] + C0*g[i] + gi[i]
    yrf = at(rf - rho); ylam = at(Lam - L - rho)
    return fw + yrf + (1 + wC)*(ylam + 2*fL)
def bound(cst, tc, KN, step=0.05, Tlo=18, Thi=34, **kw):
    def rhs(la):
        a = math.exp(la); best = None
        for i in range(int((Thi-Tlo)/step)+1):
            T = Tlo + step*i; m = Mw(a, T, KN, **kw)
            if m is not None and (best is None or m < best[0]): best = (m, T)
        return cst + tc*best[0], best[1]
    lo, hi = 10.0, 60.0
    for _ in range(30):
        mid = (lo+hi)/2
        if rhs(mid)[0] >= math.exp(mid): lo = mid
        else: hi = mid
    return lo/math.log(10), rhs(lo)[1]
if __name__ == '__main__':
    print("DL=%.4f t*=%.4f u*=%s" % (DL, TS, {k: round(v, 4) for k, v in US.items()}))
    d = float(sys.argv[1]) if len(sys.argv) > 1 else 0.005; st = float(sys.argv[2]) if len(sys.argv) > 2 else 0.05
    for lab, cst, kw in [("old K, no island, cone2", 9, dict(KN=I.KN, island=False)),
                         ("K'' + island, cone2", 9, dict(KN=K2)),
                         ("K'' + island, aud cone6", 7, dict(KN=K2, wC=6/11)),
                         ("K'' no island (hyp)", 9, dict(KN=K2, island=False))]:
        KN = kw.pop('KN')
        print(lab, "C'' %.3f (T*=%.2f)" % bound(cst, 5.5, KN, step=st, d=d, **kw), flush=True)
