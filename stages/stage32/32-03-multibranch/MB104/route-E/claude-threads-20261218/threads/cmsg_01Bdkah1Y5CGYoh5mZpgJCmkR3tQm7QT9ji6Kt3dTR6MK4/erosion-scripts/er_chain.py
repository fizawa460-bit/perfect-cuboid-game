r"""sub-erosion.md chain.  Copy of the Lemma-Y chain (cboost-scripts/rn_ceff.py = renewal-scripts/rn.py 'free' mode);
originals are NOT edited.  Only the bound on Ehat(s) = A(U_s) - pi|C| - pi N_L changes:
  (Y)   -E' >= (E - sigma L_F)/sigma                         [Lemma Y, audited]
  (E1)  -E' >= (E - R(s) - c L_F)/c,  c = c_eff(cut)         [sub-erosion E1: per-curve form of (T) + weights]
        R(s) = 2 pi (k + N_L + N_cap(s)),  N_cap(s) <= 2 pi a / A_min(s)   [E2 + area budget]
        A_min(s) = max(pi (G(s - D) - 2) - Lcut sinh D, 0.965 G(s - D), 2*0.965),  D = D(cut)
  G(v) = lower bound for the number of cone points of a clean short cap whose cones are at depth >= v:
        'rig'  : 2 + I(v - 0.87)/pi,  I' = (I + 2 pi)/(alpha + tanh w), I(0) = 0      [E3, proved, rate 0.327]
        'ann'  : 2 + l0 sinh(v)/pi                [E3 annular case only -> CONDITIONAL (no branching in caps)]
        ('tree', kap): 2 e^{kap v}                [CONJECTURE, tree model of the cap]
The ODE is integrated with the rigorous one-step comparison  E(t+h) <= min(sol_Y, sol_E1)  (each linear, forcing
frozen at its max over the step)."""
import sys, os, math
FD = '/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4'
sys.path.insert(0, os.path.join(FD, 'breakdown-scripts'))
import bd2, bd
M, CL, S, Tt = bd.M, bd.CL, bd.S, bd.Tt
log = math.log; lse = S.lse; L = CL.L
RC = math.acosh(1 / (math.tan(math.pi / 8) * math.tan(math.pi / 3)))
SIG = S.sig; l0 = 2 * L; ALPHA = 2 * math.pi / l0
def Dof(Lc): return math.acosh(max(1.0, math.sinh(Lc / 2) / math.sinh(l0 / 2)))
def ceff(Lc):
    f = lambda x: (2 * math.pi + math.sqrt(max(0.0, x * x - l0 * l0))) / x
    xstar = l0 * math.sqrt(1 + 1 / ALPHA ** 2)          # max of f on [l0, inf) (= sigma)
    b1 = f(Lc) if Lc >= xstar else SIG
    return max(b1, 1.4341)                               # 1.4341 = max (pi + sqrt(x^2 - l0^2))/x  (b' >= 2)
# ---- G models
_rigI = {}
def I_rig(w, h=1e-3):
    key = round(w, 2)
    if key in _rigI: return _rigI[key]
    I, t = 0.0, 0.0
    while t < w - 1e-12:
        dt = min(h, w - t); I += dt * (I + 2 * math.pi) / (ALPHA + math.tanh(t + dt)); t += dt   # Euler, rhs at right end
        # (rhs is increasing in I and decreasing in t; right-end t and left I give a LOWER bound -> safe)
    _rigI[key] = I; return I
def G(v, model):
    if v <= 0: return 2.0
    if model == 'rig': return 2 + (I_rig(v - 0.87) / math.pi if v > 0.87 else 0.0)
    if model == 'ann': return 2 + l0 * math.sinh(v) / math.pi
    if isinstance(model, tuple) and model[0] == 'tree': return max(2.0, 2 * math.exp(model[1] * v))
    raise ValueError(model)
CFG = dict(model=None, cut=2 * l0, nl_mult=1.0)
def Ebound(T, la, s_list, k=4, h=0.02):
    """upper bounds for Ehat(s), s in s_list (increasing), from E(r1) <= 2 pi a."""
    T0 = T - RC; LF = k * math.pi * math.sinh(T0); a = math.exp(la)
    NL = math.exp(Tt.llayer(T, T0, T)); NLd = NL * CFG['nl_mult']   # NLd: dirty clusters only
    model = CFG['model']; Lc = CFG['cut']; D = Dof(Lc); c = ceff(Lc)
    def R(s):
        g = G(s - D, model)
        Amin = max(math.pi * (g - 2) - Lc * math.sinh(D), 0.965 * g, 2 * 0.965)
        return 2 * math.pi * (k + NLd + 2 * math.pi * a / Amin)
    E, t, out = 2 * math.pi * a, S.r1, []
    eY, eE = math.exp(-h / SIG), math.exp(-h / c)
    for s in s_list:
        while t < s - 1e-12:
            dt = min(h, s - t)
            e1 = math.exp(-dt / SIG) if dt != h else eY
            sol1 = SIG * LF + (E - SIG * LF) * e1
            if model is not None:
                e2 = math.exp(-dt / c) if dt != h else eE
                F = R(t) + c * LF                     # R is non-increasing in s -> value at the left end is the max
                sol2 = F + (E - F) * e2
                E = min(sol1, sol2)
            else: E = sol1
            t += dt
        out.append(E)
    return out, NL
def ynew_pair(T, la, rf, rL):
    (E1, E2), NL = Ebound(T, la, [rf - RC, rL - RC])
    f = lambda E: log(3 / (2 * math.pi)) + log(E + math.pi * NL)
    return f(E1), f(E2)
def log_M(T, la, P):
    k = P['k']; wE = P['wE']
    Lam = T - S.kappaT(T); rf = S.rho_f(T)
    if not (S.checkT(T) and rf + L < Lam and T < 400 and rf - RC >= S.r1): return None
    fw = lse(log(k) + S.logNv(L), log(max(.5, wE)) + Tt.llayer(T, L, T))
    fL = Tt.llayer(T, T - L, T)
    y1, y2 = ynew_pair(T, la, rf, Lam - L)
    Cc = lse(y2, log(P.get('cfl', 1.0)) + fL)
    return lse(lse(fw, y1), log(1 + P['wC']) + Cc)
def bound(Thi=24.0, dT=0.1, **kw):
    P = dict(bd.DEF); P.update(kw); P.setdefault('cfl', 1.0); bd.setup(P)
    T0 = S.ch['R0']
    while not S.checkT(T0): T0 += 0.01                    # same T grid as bd.bound (T0 + 0.1 i), truncated at Thi
    Ts = [T0 + dT * i for i in range(int((Thi - T0) / dT) + 1)]
    def best(la):
        vals = [(v, T) for T in Ts for v in [log_M(T, la, P)] if v is not None]
        return min(vals)
    lo, hi = 10.0, 40.0
    for _ in range(36):
        mid = (lo + hi) / 2
        if lse(log(P['cst']), log(P['tc']) + best(mid)[0]) >= mid: lo = mid
        else: hi = mid
    return lo / S.L10, best(lo)[1]
ROWS = [("C''", dict()), ("K_near", dict(tc=1.5, cst=3, wC=0.0, wE=2/3)),
        ("C'", dict(tc=49/6, cst=11, wC=2/7, wE=26/49)), ("C'' cone6", dict(cst=7, wC=6/11))]
def run(label, rows=ROWS[:1], **cfg):
    CFG.update(dict(model=None, cut=2 * l0, nl_mult=1.0)); CFG.update(cfg)
    out = []
    for lab, kw in rows:
        b, Tb = bound(**kw); out.append("%s %.3f (T*=%.1f)" % (lab, b, Tb))
    print("%-46s " % label + " | ".join(out), flush=True)
if __name__ == '__main__':
    print("l0=%.4f sigma=%.4f  c_eff(2l0)=%.4f D(2l0)=%.3f | c_eff(5.5)=%.4f D=%.3f | c_eff(8)=%.4f D=%.3f" % (
        l0, SIG, ceff(2 * l0), Dof(2 * l0), ceff(5.5), Dof(5.5), ceff(8), Dof(8)))
    print("G_rig(v): " + "  ".join("%g:%.3g" % (v, G(v, 'rig')) for v in (2, 4, 6, 8, 10, 12)))
    print("G_ann(v): " + "  ".join("%g:%.3g" % (v, G(v, 'ann')) for v in (2, 4, 6, 8, 10, 12)))
    run("Lemma Y only via ODE (check 11.266)", rows=ROWS)
    run("E1 + rigorous cap lemma (rate 0.327)", model='rig')
    for cut in (5.5, 2 * l0, 7.0, 8.0):
        run("E1 + ANNULAR caps (cond.), cut=%.2f" % cut, model='ann', cut=cut)
    for kap in (0.4375, 0.5, 0.5713, 0.6143, 0.8):
        run("E1 + tree caps kappa=%.4f (conj.), cut=2l0" % kap, model=('tree', kap))
    run("E1 + annular caps, N_L dirty term x0 (sens.)", model='ann', nl_mult=1e-9)
