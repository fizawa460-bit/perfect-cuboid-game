r"""Copy of renewal-scripts/rn.py ('free' mode, Lemma Y chain) with the P'' decay e^{-c(s - r1)} replaced by a general
decay profile  Ehat(s) <= 2 pi a * D(s) + sigma L_F + pi N_L  (D(r1) = 1).  Profiles:
  const(c)      D = e^{-c (s - r1)}                                 (c = 1/sigma reproduces 11.266)
  ceff(f)       D = exp(-int_{r1}^s c(t) dt)  for an s-dependent rate c(t)
  coreE(kappa)  joint ODE from the sphere-tree identity (sub-cboost.md (T)):  -E' >= max(E/sigma, E - Psi(s)),
                Psi(s) <= 2 pi a e^{-kappa (s - r1)}  [Psi bound = HYPOTHESIS 'core erosion', not proved]
The original rn.py is not modified; this file only re-implements ynew/log_M with D(s)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); BD = os.path.join(HERE, '..', 'breakdown-scripts')
sys.path.insert(0, BD)
import bd2, bd
M, CL, S, Tt = bd.M, bd.CL, bd.S, bd.Tt
log = math.log; lse = S.lse; L = CL.L
RC = math.acosh(1 / (math.tan(math.pi / 8) * math.tan(math.pi / 3)))
SIG = S.sig
def D_const(c):
    return lambda s: -c * (s - S.r1)
def D_ceff(cfun, h=1e-3):
    def logD(s):
        n = max(1, int((s - S.r1) / h)); dt = (s - S.r1) / n
        return -sum(cfun(S.r1 + (i + 0.5) * dt) for i in range(n)) * dt
    return logD
def D_coreE(kappa, h=2e-3):
    """E(r1)=1; E' = -max(E/sigma, E - e^{-kappa(s-r1)}) (worst case allowed by both inequalities); returns log E."""
    cache = {}
    def logD(s):
        key = round(s, 3)
        if key in cache: return cache[key]
        E, t = 1.0, S.r1
        while t < s - 1e-12:
            dt = min(h, s - t)
            f = lambda E_, t_: -max(E_ / SIG, E_ - math.exp(-kappa * (t_ - S.r1)))
            k1 = f(E, t); k2 = f(E + dt / 2 * k1, t + dt / 2); k3 = f(E + dt / 2 * k2, t + dt / 2); k4 = f(E + dt * k3, t + dt)
            E += dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4); t += dt
        cache[key] = log(E); return cache[key]
    return logD
LOGD = D_const(S.c_new)
def ynew(T, la, r, k=4):
    T0 = T - RC; s = r - RC
    Lam = T - S.kappaT(T)
    assert S.r1 <= s and r <= Lam
    area = log(2 * math.pi) + la + LOGD(s)
    flo = log(SIG * k * math.pi) + S.g['lsinh'](T0)
    NL = Tt.llayer(T, T0, T)
    return log(3 / (2 * math.pi)) + lse(lse(area, flo), log(math.pi) + NL)
def log_M(T, la, P):
    k = P['k']; wE = P['wE']
    Lam = T - S.kappaT(T); rf = S.rho_f(T)
    if not (S.checkT(T) and rf + L < Lam and T < 400 and rf - RC >= S.r1): return None
    fw = lse(log(k) + S.logNv(L), log(max(.5, wE)) + Tt.llayer(T, L, T))
    fL = Tt.llayer(T, T - L, T)
    y1 = ynew(T, la, rf); y2 = ynew(T, la, Lam - L)
    Cc = lse(y2, log(P.get('cfl', 1.0)) + fL)
    return lse(lse(fw, y1), log(1 + P['wC']) + Cc)
bd.log_M = log_M
ROWS = [("C''", dict()), ("K_near", dict(tc=1.5, cst=3, wC=0.0, wE=2/3)),
        ("C'", dict(tc=49/6, cst=11, wC=2/7, wE=26/49)), ("C'' cone6", dict(cst=7, wC=6/11))]
def run(label, logd, rows=ROWS):
    global LOGD
    LOGD = logd; out = []
    for lab, kw in rows:
        b, Tb = bd.bound(cfl=1.0, **kw); out.append("%s %.3f (T*=%.1f)" % (lab, b, Tb))
    print("%-34s " % label + " | ".join(out), flush=True)
if __name__ == '__main__':
    c0 = S.c_new
    run("P'' c=1/sigma (check 11.266)", D_const(c0))
    print("-- conditional / model profiles (NOT claims) --")
    run("const c=0.4471 (P''' rate, no pref)", D_const(0.4471), ROWS[:1])
    run("const c=0.483 (P''' + erosion k=0.6)", D_const(0.483), ROWS[:1])
    run("const c=0.5713 (tree-model ceiling)", D_const(0.5713), ROWS[:1])
    run("const c=0.6143 (aligned tree)", D_const(0.6143), ROWS[:1])
    for kap in (0.5, 0.5713, 0.6143):
        run("core-erosion ODE kappa=%.4f" % kap, D_coreE(kap), ROWS[:1])
    # s-dependent rate: 1/sigma below s1, kappa above (switch after a lag)
    for s1, kap in ((3.0, 0.5713), (5.0, 0.5713)):
        run("c(s)=1/sig, then %.3f for s>%.0f" % (kap, s1), D_ceff(lambda t, s1=s1, kap=kap: c0 if t < s1 else kap), ROWS[:1])
