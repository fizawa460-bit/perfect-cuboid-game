"""Second implementation of the three changes of sub-breakdown.md on top of the audited independent chain
layer-scripts/ind_layer.py (closed-form E_beta, own M(D), own renewal solver):
 (i) start: y0 = 3 N_V + F_new + (2k-6) + (2a+4) max_e c(e)/M(rho + l - DL - u*(e+1))   [was (1 + 16/5) N_V + F_old]
 (ii) |C| <= y(Lambda - l) + f_L                                                      [was + 2 f_L]
 (iii) N_V = #[T, T+R_c)/2-smooth + (2 pi a e^{-c(rho - R_c - r1)} + sigma k pi sinh T) / (2 pi/3)"""
import math, importlib.util
F = '/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4'
spec = importlib.util.spec_from_file_location('il', F + '/layer-scripts/ind_layer.py')
IL = importlib.util.module_from_spec(spec); spec.loader.exec_module(IL)
IC = IL.IC; CI = IC.CI; I = IC.I; L = IC.L; lay, geo, TA = IC.lay, IC.geo, IC.TA
RC = math.acosh(1 / (math.tan(math.pi / 8) * math.tan(math.pi / 3)))
def Mw3(a, T, KN, wC=2/11, E=6/11, d=0.005, start=True, cfl=1.0, kite=True, US=None):
    US = US or IL.US_NEW
    Lam, rho, rf, ok = geo(round(T, 6), True)
    if not ok or rho < 5 or rf - rho <= L or rf + L >= Lam: return None
    fw = lay(0, L) + E * lay(L, T)
    an_old = {n: I.KN[n] - I.KN[n + 1] for n in range(2, 8)}
    Fold = sum(an_old[n] * lay(T - TA[n + 1], T) for n in range(2, 8)) / 2
    an, A, steps = CI.make(KN, d)
    Fnew = sum(an[n] * lay(T - TA[n + 1], T) for n in range(2, 8)) / 2
    fL = lay(T - L, T)
    k = 4
    def fI(s):
        R = rho + s - CI.DL
        return (2 * a + 4) * max(c * math.exp(-IC.logM(R - US[e])) for e, c in IC.CE.items())
    if kite:
        area = 2 * math.pi * a * math.exp(-I.c * (rho - RC - I.r1))
        NV = lay(T, T + RC) / 2 + (area + I.sig * I.k * math.pi * math.sinh(T)) / (2 * math.pi / 3)
    else:
        area = 2 * math.pi * a * math.exp(-I.c * (rho - L / 2 - I.r1))
        NV = lay(T, T + L / 2) / 2 + (area + I.sig * I.k * math.pi * math.sinh(T)) / (2 * I.AV)
    if start: y0 = 3 * NV + Fnew + (2 * k - 6) + fI(L)
    else: y0 = (1 + I.KF) * NV + Fold
    C0 = Fnew + max(0.0, 2 * k - 6)
    N = int((Lam - L - rho) / d) + 2
    u = CI.solve(None, N, d, A, steps, 1.0); g = CI.solve(lambda s: 1.0, N, d, A, steps, 0.0)
    gi = CI.solve(fI, N, d, A, steps, 0.0)
    def at(s): i = int(s / d); return y0 * u[i] + C0 * g[i] + gi[i]
    return fw + at(rf - rho) + (1 + wC) * (at(Lam - L - rho) + cfl * fL)
IC.Mw2 = Mw3
if __name__ == '__main__':
    K2 = CI.K2
    for lab, cst, tc, kw in [("audited (L)+(N) (13.643)", 9, 5.5, dict(start=False, cfl=2.0, kite=False)),
                             ("(i) only", 9, 5.5, dict(cfl=2.0, kite=False)),
                             ("(i)+(ii)+(iii)", 9, 5.5, dict()),
                             ("(i)+(ii')+(iii)", 9, 5.5, dict(cfl=0.5)),
                             ("cone6 (i)+(ii)+(iii)", 7, 5.5, dict(wC=6/11)),
                             ("K_near (i)+(ii)+(iii)", 3, 1.5, dict(wC=0.0, E=2/3)),
                             ("C' (i)+(ii)+(iii)", 11, 49/6, dict(wC=2/7, E=26/49))]:
        print(lab, "%.3f (T*=%.2f)" % IC.bound(cst, tc, K2, step=0.1, d=0.01, Tlo=17, Thi=34, **kw), flush=True)
