r"""sub-cap.md chain.  Base = copy of CX2-scripts/audit/chain.py (base_chain.py, hyb mode, D_h depth, Lemma B areas,
beta~).  Originals are NOT edited.  Only the bound on Ehat(s) = A(U_s) - pi|C| - pi N_L changes:

 (Y)   -E' >= (E - sigma L_F)/sigma                                   [Lemma Y, audited]
 (E1') -E' >= (E - c L_F - R(s))/c        for s >= asinh(1/c),  c in [c1, sigma], c1 = sqrt(1+(pi/l0)^2) = 1.4339
        R(s) = 2 k g(c) + (2a+4) rho_c(s)                              [sub-cap (C1)(C2)]
        g(c) = 2 pi - l0 sqrt(c^2-1)   (max over L of the cap-circle excess 2pi + sqrt(L^2-l0^2) - cL)
        rho_c(s) = max_{l0 <= L <= Lc(c)} phi_c(L) / G(s - D(L)),  phi_c(L) = (2pi + sqrt(L^2-l0^2) - cL)^+,
        D(L) = acosh(sinh(L/2)/sinh(l0/2))                             [E2]
   dirty caps (layer point / C or layer island / floor inside) cost 0 (slack >= pi >= g(c)), floor caps <= k.
 G(v) = lower bound for #cone points of a clean cap whose cone points are all at distance >= v from its core:
   'rig'        : max(3, 2 + I(v-0.87)/pi), I' = (I+2pi)/(alpha+tanh w)   [E3, proved, rate 0.327]
   ('tree', k, b): b e^{k v}   [CONJECTURE / model]
   'ann'        : 2 + l0 sinh v / pi   [conditional: no branching]
ODE: rigorous one-step comparison  E(t+h) <= min(sol_Y, sol_E1), forcing frozen at its max over the step.
Then a <= cst + tc * min_T M(a, T) is solved for the largest a (M is no longer affine in a)."""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import base_chain as B
pi = math.pi; L = B.L; l0 = B.l0; SIG = B.sigma; Rc = B.Rc; r1 = B.r1
ALPHA = 2 * pi / l0; C1 = math.sqrt(1 + (pi / l0) ** 2)
def Dof(Lc): return math.acosh(max(1.0, math.sinh(Lc / 2) / math.sinh(l0 / 2)))
def gof(c): return 2 * pi - l0 * math.sqrt(c * c - 1)
def phi(c, x): return max(0.0, 2 * pi + math.sqrt(max(0.0, x * x - l0 * l0)) - c * x)
def Lcut(c):
    lo, hi = l0 * c / math.sqrt(c * c - 1), 100.0
    for _ in range(100):
        m = (lo + hi) / 2
        if 2 * pi + math.sqrt(m * m - l0 * l0) - c * m > 0: lo = m
        else: hi = m
    return hi
# ---------------- G models
_rig = {}
def I_rig(w, h=1e-3):
    key = round(w, 3)
    if key in _rig: return _rig[key]
    I, t = 0.0, 0.0
    while t < w - 1e-12:
        dt = min(h, w - t); I += dt * (I + 2 * pi) / (ALPHA + math.tanh(t + dt)); t += dt   # lower bound (as er_chain)
    _rig[key] = I; return I
def G(v, model):
    if v <= 0: return 2.0
    if model == 'rig': return max(3.0, 2 + (I_rig(v - 0.87) / pi if v > 0.87 else 0.0))
    if model == 'ann': return 2 + l0 * math.sinh(v) / pi
    if isinstance(model, tuple) and model[0] == 'tree': return max(3.0, model[2] * math.exp(model[1] * v))
    raise ValueError(model)
def rho_table(c, model, smax=14.0, ds=0.01, nL=400):
    """rho[i] >= max_L phi_c(L)/G(s_i - D(L)), rigorous via sub-interval bounds; s_i = i*ds."""
    Lc = Lcut(c); Ls = [l0 + (Lc - l0) * j / nL for j in range(nL + 1)]
    seg = []
    for j in range(nL):
        a_, b_ = Ls[j], Ls[j + 1]
        phimax = max(0.0, 2 * pi + math.sqrt(b_ * b_ - l0 * l0) - c * a_)     # upper bound of phi on [a_,b_]
        seg.append((phimax, Dof(b_)))                                       # D increasing -> worst at b_
    out = []
    for i in range(int(smax / ds) + 2):
        s = i * ds
        out.append(max(p / G(s - d, model) for p, d in seg))
    return out
# ---------------- chain
class CapChain(B.Chain):
    def __init__(self, c=None, model=None, ds=0.01, **kw):
        super().__init__('hyb', **kw)
        self.c, self.model, self.ds = c, model, ds
        if c is not None:
            assert C1 - 1e-9 <= c <= SIG
            self.g = gof(c); self.rho = rho_table(c, model, ds=ds); self.sE = math.asinh(1 / c)
    def Ehat(self, a, s0, E0, LF, s_list):
        """upper bounds for Ehat at s_list (increasing, >= s0)."""
        c, ds = self.c, self.ds; out = []; E, t = E0, s0
        eY = math.exp(-ds / SIG); eE = math.exp(-ds / c) if c else 0.0
        k = self.kc + self.ks
        for s in s_list:
            while t < s - 1e-12:
                dt = min(ds, s - t)
                e1 = eY if dt == ds else math.exp(-dt / SIG)
                E1 = SIG * LF + (E - SIG * LF) * e1
                if c is not None and t >= self.sE:
                    i = int(t / ds + 1e-9)                       # rho at left end (rho non-increasing)
                    F = c * LF + 2 * k * self.g + (2 * a + 4) * self.rho[i]
                    e2 = eE if dt == ds else math.exp(-dt / c)
                    E = min(E1, F + (E - F) * e2)
                else:
                    E = E1
                t += dt
            out.append(E)
        return out
    def Mval(self, a, T, start, wC, wE):
        La = self.bis(lambda m: self.err(T, m, m) < L, 0.0, T)
        rf = self.bis(lambda m: self.err(T, m + 1, La) < B.EPS0 and T - m - 2 >= B.TAU, 0.0, T)
        if T < self.seedT or T - La / 2 - 1 < B.TAU or rf - Rc < r1 or rf + L >= La: return None
        if (La - L) / 2 < 1 or self.err(T, (La - L) / 2 + 1, La) >= B.EPS0: return None
        T0 = T - Rc; LF = self.LF(T0); NL = self.nvert(T0, T)
        fw = self.nvert(0.0, L) + max(0.5, wE) * self.nvert(L, T)
        fL = self.nvert(T - L, T); r2 = La - L
        sl = [rf - Rc, r2 - Rc]
        Ep = self.Ehat(a, r1, 2 * pi * a, LF, sl)
        if start == 'disk':
            # |C| <= y(La - L) + f_L with the plain Lemma-Y bound (as base chain), label7 s.4 start at S0
            S0 = B.S0; q = math.cosh(S0) - 1; Nlow = self.nvert(0.0, T)
            Cabs = 1.5 / pi * (Ep[1] + pi * NL) + fL
            E0 = 2 * pi * a - pi * q * (2 * a + 4 - Cabs - Nlow)
            Ed = self.Ehat(a, S0, E0, LF, sl)
            Ep = [min(x, y) for x, y in zip(Ep, Ed)]
        y1, y2 = [1.5 / pi * (E + pi * NL) for E in Ep]
        return fw + y1 + (1 + wC) * (y2 + fL), (La, rf)
    def bound(self, start='disk', cst=9, tc=5.5, wC=2/11, wE=6/11, T1=17.6, T2=19.6, h=0.04):
        Ts = [T1 + h * i for i in range(int((T2 - T1) / h) + 1)]
        def best(a):
            vals = [(v[0], T) for T in Ts for v in [self.Mval(a, T, start, wC, wE)] if v is not None]
            return min(vals)
        lo, hi = 9.0, 12.5
        for _ in range(28):
            mid = (lo + hi) / 2; a = 10 ** mid
            if cst + tc * best(a)[0] >= a: lo = mid
            else: hi = mid
        return lo, best(10 ** lo)[1]
ROWS = [("C''", {}), ("K_near", dict(cst=3, tc=1.5, wC=0.0, wE=2/3, T1=14.0, T2=16.4)),
        ("C'", dict(cst=11, tc=49/6, wC=2/7, wE=26/49, T1=18.4, T2=20.4)), ("cone6", dict(cst=7, wC=6/11, T1=17.8, T2=19.8))]
def run(label, rows=ROWS[:1], start='disk', **cfg):
    ch = CapChain(**cfg); out = []
    for lab, kw in rows:
        b, Tb = ch.bound(start=start, **kw); out.append("%s %.3f (T*=%.2f)" % (lab, b, Tb))
    print("%-52s %s " % (label, start) + " | ".join(out), flush=True)
if __name__ == '__main__':
    print("l0=%.4f sigma=%.4f c1=%.5f" % (l0, SIG, C1))
    print("G_rig  : " + "  ".join("%g:%.3g" % (v, G(v, 'rig')) for v in (4, 6, 7, 8, 9, 10)))
    run("Lemma Y only (check 11.359 / 11.573)", rows=ROWS)
    run("Lemma Y only plain", start='plain')
    for c in (1.6, 1.8936, 2.0, 2.1, 2.2):
        run("E1' rig  c=%.4f" % c, c=c, model='rig')
