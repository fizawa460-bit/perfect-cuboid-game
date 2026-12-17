# Independent recomputation of sub-tight's final C'' row (and switch-off variants). Only constants from chain22.
import math, sys
src = open('/home/user/work/chain22.py').read(); head = src[:src.index('L10 = log(10)')]
g = {}; exec(compile(head.replace('EPS0 = 0.2\n', 'EPS0 = 0.13\n'), 'm', 'exec'), g)
R0 = g['chain']()['R0']
BETA, K1, GAMMA, HFAC = g['BETA'], g['K1'], g['GAMMA'], g['HFAC']
L = math.acosh(1 + math.sqrt(2)); AV = math.pi * (math.cosh(L/2) - 1)
al = 2*math.pi/(2*L); sig = math.sqrt(1 + al*al); c = 1/sig; r1 = math.asinh(1/sig)
EPS0, TAU, SEEDMAX, k = 0.13, 5.0, 4.8969, 4
# ---- transport: closed form (G) or script form
def direct_cf(T, s): return BETA*K1*math.exp(1-T)*(s*math.exp(s) + math.sinh(s))
def err_cf(T, s, Lam):
    top = max(Lam, SEEDMAX); E = direct_cf(T, top)
    if E >= L: return float('inf')
    return direct_cf(T, s) + 2*math.sinh(E/2)*math.sinh(s)/math.sinh(top)
def kap_old(T): return 1 + math.log(BETA*K1/L) + math.log((1 + HFAC*GAMMA)*T + 0.5)
def err_old(T, s, Lam):
    Lm = max(Lam, SEEDMAX)
    return BETA*K1*(s+0.5)*math.exp(1+s-T) + HFAC*BETA*GAMMA*K1*Lm*math.exp(1+s-T)
def bis(pred, lo, hi):
    for _ in range(80):
        m = (lo+hi)/2
        if pred(m): lo = m
        else: hi = m
    return lo
from functools import lru_cache
@lru_cache(None)
def geo(T, G):
    if G:
        Lam = bis(lambda m: err_cf(T, m, m) < L, 0, T); err = err_cf
    else:
        Lam = T - kap_old(T); err = err_old
    rho = (Lam - L)/2
    ok = rho >= 1 and T - Lam/2 - 1 >= TAU and err(T, rho+1, Lam) < EPS0
    if not G: ok = ok and err_old(T, Lam, Lam) < L
    rf = bis(lambda m: err(T, m+1, Lam) < EPS0 and T - m - 2 >= TAU, 0, T)
    return Lam, rho, rf, ok
# ---- gap thresholds and weights
def taus(R=5.0):
    cp = lambda t: (math.cosh(R)*math.cosh(L) - math.cosh(R+t))/(math.sinh(R)*math.sinh(L))
    out = {2: 0.0, 8: L}
    for n in range(3, 8):
        tgt = math.cos(math.radians(22.5*n)); out[n] = 1 - 0 and bis(lambda t: not (cp(t) < tgt), 0, L)
    return out
TA = taus()
KN = {2: 2.8, 3: 2.4, 4: 2.0, 5: 1.6, 6: 1.2, 7: 0.8, 8: 0.0}; KF = 3.2
an = {n: KN[n] - KN[n+1] for n in range(2, 8)}
def renewal(delta=0.0005, smax=30.0):
    A = sum(an.values()); steps = [(math.ceil(TA[n+1]/delta - 1e-9), an[n]) for n in range(2, 8)]
    N = int(smax/delta); n0 = math.ceil(L/delta); u = [1.0]*(N+1)
    for i in range(n0, N+1): u[i] = min(u[i-1], sum(a*u[i-s] for s, a in steps)/(1+A))
    return lambda s: 1.0 if s < L else u[min(N, int(s/delta))]
U = renewal()
lay = lambda s1, s2: k*(math.cosh(s2 + L/2) - math.cosh(max(s1 - L/2, 0)))/(math.cosh(L/2) - 1)
def Mw(a, T, G=True, wC=2/11, E=6/11, floorgrad=True, start=3, halfF=True):
    Lam, rho, rf, ok = geo(round(T, 6), G)
    if not ok or rho < 5 or rf - rho <= L or rf + L >= Lam: return None
    if E is None: fw = lay(0, T)
    else: fw = lay(0, L) + E*lay(L, T)
    if floorgrad:
        F = sum(an[n]*lay(T - TA[n+1], T) for n in range(2, 8)); fL = lay(T - L, T)
    else:
        F = KF*lay(0, T); fL = lay(0, T)
    if halfF and E is not None: F /= 2
    r = rho - L/2
    area = 2*math.pi*a*math.exp(-c*(r - r1))
    if start == 3:
        NV = lay(T, T + L/2)/2 + (area + sig*k*math.pi*math.sinh(T))/(2*AV)
    else:   # audited start: near + old M_bad, unit A_V, L_F <= 2 k pi sinh T, + lnear
        NV = lay(0, T + L/2) + (area + sig*k*2*math.pi*math.sinh(T))/AV + lay(0, R0)
    y0 = (1 + KF)*NV + (F if start == 3 else 0.0)
    yrf = F + y0*U(rf - rho); ylam = F + y0*U(Lam - L - rho)
    C = ylam + 2*fL
    return fw + yrf + (1 + wC)*C
def bound(const, coef, step=0.01, **kw):
    def rhs(la):
        a = math.exp(la); best = None
        for i in range(int(60/step)):
            T = 14 + step*i; m = Mw(a, T, **kw)
            if m is not None and (best is None or m < best[0]): best = (m, T)
        return const + coef*best[0], best[1]
    lo, hi = 10.0, 60.0
    for _ in range(40):
        mid = (lo+hi)/2
        if rhs(mid)[0] >= math.exp(mid): lo = mid
        else: hi = mid
    return lo/math.log(10), rhs(lo)[1]
if __name__ == '__main__':
    print("taus", {n: round(v, 4) for n, v in TA.items()})
    for T in (25, 27, 30): print(T, ["%.3f" % x for x in geo(T, True)[:3]], ["%.3f" % x for x in geo(T, False)[:3]])
    rows = sys.argv[1:] or ['full']
    for name in rows:
        kw = dict(full=dict(), noA=dict(wC=6/11), noAE=dict(wC=6/11, E=None),
                  noC1=dict(start=0), noB=dict(floorgrad=False), noG=dict(G=False),
                  only_aud=dict(wC=6/11), none=dict(start=0, floorgrad=False, wC=1.0, E=None, G=False))[name]
        const = 9 if kw.get('wC', 2/11) == 2/11 else 7
        print(name, "C'': log10 a <= %.3f (T*=%.2f)" % bound(const, 5.5, step=0.02, **kw), flush=True)
