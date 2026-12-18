"""Second implementation for sub-layer.md, on top of the audited independent chain collar2-scripts/audit/ind_collar2.py
(closed-form E_beta, own M(D), own renewal solver).  Changes: (L) constant C0 = Fnew + max(0, cmax*k - 6) (no layer
count); (N) u*(e) from coast_min(u) = (l0 - 2u)^+ + 2 gd(min(u, l)) cosh u, solved here by its own bisection."""
import math, sys, importlib.util
F = '/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4'
spec = importlib.util.spec_from_file_location('ic', F + '/collar2-scripts/audit/ind_collar2.py')
IC = importlib.util.module_from_spec(spec); spec.loader.exec_module(IC)
CI = IC.CI; I = IC.I; L = IC.L; lay, geo, TA = IC.lay, IC.geo, IC.TA
def gd(x): return 2 * math.atan(math.tanh(x / 2))
def cm(u): return max(0.0, 2 * L - 2 * u) + 2 * gd(min(u, L)) * math.cosh(u)     # = l0 - 2u + 2gd(u)cosh u for u <= l
US_NEW = {}
for e in range(2, 6):
    US_NEW[e] = 0.0 if cm(1e-12) >= e * L - 1e-12 else CI.bis(lambda u: cm(u) - e * L, 1e-12, 10)
def Mw2(a, T, KN, wC=2/11, E=6/11, d=0.005, cmax=2, layer=False, US=None):
    Lam, rho, rf, ok = geo(round(T, 6), True)
    if not ok or rho < 5 or rf - rho <= L or rf + L >= Lam: return None
    fw = lay(0, L) + E * lay(L, T)
    an_old = {n: I.KN[n] - I.KN[n + 1] for n in range(2, 8)}
    Fold = sum(an_old[n] * lay(T - TA[n + 1], T) for n in range(2, 8)) / 2
    an, A, steps = CI.make(KN, d)
    Fnew = sum(an[n] * lay(T - TA[n + 1], T) for n in range(2, 8)) / 2
    fL = lay(T - L, T)
    area = 2 * math.pi * a * math.exp(-I.c * (rho - L / 2 - I.r1))
    NV = lay(T, T + L / 2) / 2 + (area + I.sig * I.k * math.pi * math.sinh(T)) / (2 * I.AV)
    y0 = (1 + I.KF) * NV + Fold
    k = 4
    C0 = Fnew + max(0.0, cmax * (k + (lay(T - CI.DL, T) if layer else 0.0)) - 6)
    N = int((Lam - L - rho) / d) + 2
    def fI(s):
        R = rho + s - CI.DL
        return (2 * a + 4) * max(c * math.exp(-IC.logM(R - US[e])) for e, c in IC.CE.items())
    u = CI.solve(None, N, d, A, steps, 1.0); g = CI.solve(lambda s: 1.0, N, d, A, steps, 0.0)
    gi = CI.solve(fI, N, d, A, steps, 0.0)
    def at(s): i = int(s / d); return y0 * u[i] + C0 * g[i] + gi[i]
    return fw + at(rf - rho) + (1 + wC) * (at(Lam - L - rho) + 2 * fL)
IC.Mw2 = Mw2
if __name__ == '__main__':
    K2 = CI.K2
    print("u* old", {e: round(v, 4) for e, v in CI.US.items()}, " new", {e: round(v, 4) for e, v in US_NEW.items()})
    for lab, cst, tc, kw in [("collar2 (should be 13.88)", 9, 5.5, dict(layer=True, US=CI.US)),
                             ("C'' (L)", 9, 5.5, dict(US=CI.US)),
                             ("C'' (L)+(N)", 9, 5.5, dict(US=US_NEW)),
                             ("C'' cone6 (L)+(N)", 7, 5.5, dict(wC=6/11, US=US_NEW)),
                             ("K_near (L)+(N)", 3, 1.5, dict(wC=0.0, E=2/3, US=US_NEW)),
                             ("C' (L)+(N)", 11, 49/6, dict(wC=2/7, E=26/49, US=US_NEW))]:
        print(lab, "%.3f (T*=%.2f)" % IC.bound(cst, tc, K2, step=0.1, d=0.01, **kw), flush=True)
