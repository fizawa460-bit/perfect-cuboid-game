# Independent check of sub-collar2: closed-form E_beta, own M(D), own chain on top of audit-leaf's chain_ind (audited).
import math, sys, importlib.util
F='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4'
spec = importlib.util.spec_from_file_location('ci', F+'/leaf-scripts/audit/chain_ind.py')
CI = importlib.util.module_from_spec(spec); spec.loader.exec_module(CI)
I = CI.I; L = CI.L; lay, geo, TA = CI.lay, CI.geo, CI.TA
al = 2*math.pi/(2*L); sig = math.sqrt(1+al*al); v0 = math.asinh(1/al)
def beta(v): return sig if v >= v0 else al/math.cosh(v) + math.tanh(v)
def logEb(x):          # exact: int_0^x dv/beta = log(1 + sinh x/alpha) (x<=v0), then slope 1/sigma
    if x <= 0: return 0.0
    if x <= v0: return math.log(1 + math.sinh(x)/al)
    return math.log(1 + 1/al**2) + (x - v0)/sig
def tst(b): return CI.bis(lambda t: math.cosh(t) + b*math.sinh(t) - 2, 0, 2)
TSIG = tst(sig)
def valid(D, t, n=4000):
    if D < t: return False
    for i in range(n+1):
        v = (D-t)*i/n; s = D - v
        if math.cosh(s) + beta(v)*math.sinh(s) < 2: return False
    return True
_M = {}
def logM(D, floor=True):
    if floor: D = math.floor(D*1000)/1000
    if D in _M: return _M[D]
    best = math.log(3)
    ts = [TSIG + (L/2 - TSIG)*j/200 for j in range(201)]
    for t in ts:
        if valid(D, t, 400): best = max(best, math.log(2) + logEb(D-t) - math.log(2 - math.cosh(t)))
    _M[D] = best; return best
CE = {2: 2.0, 3: 1.5, 4: 1.0, 5: 0.5}
def Mw2(a, T, KN, wC=2/11, E=6/11, d=0.005, mode='new', cmax=2):
    Lam, rho, rf, ok = geo(round(T, 6), True)
    if not ok or rho < 5 or rf - rho <= L or rf + L >= Lam: return None
    fw = lay(0, L) + E*lay(L, T)
    an_old = {n: I.KN[n]-I.KN[n+1] for n in range(2, 8)}
    Fold = sum(an_old[n]*lay(T - TA[n+1], T) for n in range(2, 8))/2
    an, A, steps = CI.make(KN, d)
    Fnew = sum(an[n]*lay(T - TA[n+1], T) for n in range(2, 8))/2
    fL = lay(T - L, T)
    area = 2*math.pi*a*math.exp(-I.c*(rho - L/2 - I.r1))
    NV = lay(T, T + L/2)/2 + (area + I.sig*I.k*math.pi*math.sinh(T))/(2*I.AV)
    y0 = (1 + I.KF)*NV + Fold
    k = 4
    C0 = Fnew + max(0.0, cmax*(k + lay(T - CI.DL, T)) - 6)
    N = int((Lam - L - rho)/d) + 2
    def fI(s):
        R = rho + s - CI.DL
        if mode == 'old':
            return (2*a+4)*sum(0.5*CI.Q/(2*math.exp(CI.logE(R - CI.US[kk] - CI.TS))) for kk in range(2, 6))
        return (2*a+4)*max(c*math.exp(-logM(R - CI.US[e])) for e, c in CE.items())
    u = CI.solve(None, N, d, A, steps, 1.0); g = CI.solve(lambda s: 1.0, N, d, A, steps, 0.0)
    gi = CI.solve(fI, N, d, A, steps, 0.0)
    def at(s): i = int(s/d); return y0*u[i] + C0*g[i] + gi[i]
    return fw + at(rf - rho) + (1 + wC)*(at(Lam - L - rho) + 2*fL)
def bound(cst, tc, KN, step=0.1, Tlo=18, Thi=34, **kw):
    def rhs(la):
        a = math.exp(la); best = None
        for i in range(int((Thi-Tlo)/step)+1):
            T = Tlo + step*i; m = Mw2(a, T, KN, **kw)
            if m is not None and (best is None or m < best[0]): best = (m, T)
        return cst + tc*best[0], best[1]
    lo, hi = 10.0, 60.0
    for _ in range(30):
        mid = (lo+hi)/2
        if rhs(mid)[0] >= math.exp(mid): lo = mid
        else: hi = mid
    return lo/math.log(10), rhs(lo)[1]
if __name__ == '__main__':
    K2 = CI.K2
    print("alpha %.5f sigma %.5f v0 %.4f t_sig %.4f l/2 %.4f DL %.4f" % (al, sig, v0, TSIG, L/2, CI.DL))
    for D in (2, 5, 8, 10, 12, 15): print(" D=%g M=%.4g" % (D, math.exp(logM(D, False))))
    st = float(sys.argv[1]) if len(sys.argv) > 1 else 0.1; d = float(sys.argv[2]) if len(sys.argv) > 2 else 0.01
    for lab, cst, tc, kw in [("old (should be 14.43)", 9, 5.5, dict(mode='old', cmax=3)),
                             ("C'' new a+b, cmax3", 9, 5.5, dict(cmax=3)),
                             ("C'' new a+b+c", 9, 5.5, dict()),
                             ("C'' cone6 a+b+c", 7, 5.5, dict(wC=6/11)),
                             ("K_near a+b+c", 3, 1.5, dict(wC=0.0, E=2/3)),
                             ("C' a+b+c", 11, 49/6, dict(wC=2/7, E=26/49))]:
        print(lab, "%.3f (T*=%.2f)" % bound(cst, tc, K2, step=st, d=d, **kw), flush=True)
