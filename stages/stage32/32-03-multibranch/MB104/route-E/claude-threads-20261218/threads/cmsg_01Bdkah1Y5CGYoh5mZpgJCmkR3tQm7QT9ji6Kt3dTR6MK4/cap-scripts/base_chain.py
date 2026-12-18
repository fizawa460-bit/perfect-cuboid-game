"""Independent Lemma-Y chain (audit-CX2).  No project module imported.
Depth used by the chain:  D_h := 2 log(2 cosh(delta_h/2)),  delta_h = min(d1(.,D_s), d2(.,D_c)).
D_h is exactly 1-Lipschitz in X1 (|grad d2| <= coth(d1(.,D_s)/2) on {d2<=d1s}), D_h >= delta_h, D_h - delta_h <= 2e^{-delta_h}.
mode 'old'  : k-units of pi per defect as in the k_eff chains (sanity: reproduces 11.442/11.228 at ke=6, 11.567/11.353 at 8)
mode 'hyb'  : D_h depth, Lemma-B areas (D_s: 2pi per point; D_c: min(2pi(cosh hi-1)+pi, coth^2(lo/2) 2pi(cosh hi-cosh lo))),
              L_F with coth factor at Dinv(T0), transport eps(delta_h) <= -1/2 log(1-4e^{-D_h}) (beta~, K at eps~(tau))."""
import math, sys
pi = math.pi
L = math.acosh(1 + math.sqrt(2)); l0 = 2 * L
sigma = math.sqrt(1 + (2 * pi / l0) ** 2); c = 1 / sigma; r1 = math.asinh(1 / sigma)
Rc = math.acosh(1 / (math.tan(pi / 8) * math.tan(pi / 3)))
CH2 = math.cosh(L / 2) - 1; S0 = L / 2
EPS0 = 0.13; TAU = 5.0; SEEDMAX = 4.8969; RSEED = 10.78
LOG4 = 2 * math.log(2)
def Kconst(e):
    rr = math.tanh(0.5); lam = 2 / (1 - rr * rr); ff = lam ** 2 * (math.exp(2 * e) - 1)
    K = (((2 / rr) * (e + rr * rr / 4 * ff) + rr * ff) / 2 + e) / e
    return K - 1 + math.exp(e)
class Chain:
    def __init__(self, mode, kc=3, ks=1, ke=None, tau=TAU):
        self.mode, self.kc, self.ks, self.ke = mode, kc, ks, ke
        if mode == 'old':
            e = 2 * math.atanh(math.exp(-tau)); self.beta = 1 / (1 - math.exp(-2 * tau))
        else:
            x = math.exp(-tau); e = -0.5 * math.log(1 - 4 * x)      # eps(delta_h) as a function of D_h >= tau
            self.beta = e / (2 * x)                                   # eps~(D) <= 2 beta~ e^{-D} for D >= tau (x->(-log(1-4x))/(4x) incr.)
        self.K1 = Kconst(e)
        self.seedT = RSEED + L + (2 * math.log(1 + math.exp(-RSEED)) if mode == 'hyb' else 0.0)
    def direct(self, T, s): return self.beta * self.K1 * math.exp(1 - T) * (s * math.exp(s) + math.sinh(s))
    def err(self, T, s, La):
        top = max(La, SEEDMAX); E = self.direct(T, top)
        if E >= L: return math.inf
        return self.direct(T, s) + 2 * math.sinh(E / 2) * math.sinh(s) / math.sinh(top)
    @staticmethod
    def bis(pred, lo, hi):
        for _ in range(80):
            m = (lo + hi) / 2
            if pred(m): lo = m
            else: hi = m
        return lo
    # ---- areas / counts -------------------------------------------------------------------------------------
    @staticmethod
    def Dinv(x):            # delta_h as function of D_h ; 0 below 2log2
        if x <= LOG4: return 0.0
        return 2 * math.acosh(math.exp(x / 2) / 2)
    def area_band(self, lo, hi):
        """X1-area of {delta_h in [lo,hi)}"""
        As = self.ks * 2 * pi * (math.cosh(hi) - math.cosh(lo))
        a1 = 2 * pi * (math.cosh(hi) - 1) + pi                     # (B1): whole sublevel set
        a2 = (1 / math.tanh(lo / 2)) ** 2 * 2 * pi * (math.cosh(hi) - math.cosh(lo)) if lo > 0 else math.inf
        return As + self.kc * min(a1, a2)
    def nvert(self, s1, s2):
        if self.mode == 'old':
            return self.ke * (math.cosh(s2 + L / 2) - math.cosh(max(s1 - L / 2, 0.0))) / CH2
        lo = self.Dinv(s1 - L / 2) if s1 - L / 2 > 0 else 0.0
        hi = self.Dinv(s2 + L / 2)
        return self.area_band(lo, hi) / (pi * CH2)
    def LF(self, T0):
        if self.mode == 'old': return self.ke * pi * math.sinh(T0)
        t = self.Dinv(T0)
        return 2 * pi * math.sinh(t) * (self.ks + self.kc / math.tanh(t / 2))
    # ---- chain ----------------------------------------------------------------------------------------------
    def affine(self, T, start, wC, wE):
        La = self.bis(lambda m: self.err(T, m, m) < L, 0.0, T)
        rf = self.bis(lambda m: self.err(T, m + 1, La) < EPS0 and T - m - 2 >= TAU, 0.0, T)
        if T < self.seedT or T - La / 2 - 1 < TAU or rf - Rc < r1 or rf + L >= La: return None
        if (La - L) / 2 < 1 or self.err(T, (La - L) / 2 + 1, La) >= EPS0: return None
        T0 = T - Rc
        cy = 1.5 / pi * (sigma * self.LF(T0) + pi * self.nvert(T0, T))
        fw = self.nvert(0.0, L) + max(0.5, wE) * self.nvert(L, T)
        fL = self.nvert(T - L, T)
        r2 = La - L
        def ap(r): return 2 * pi * math.exp(-c * (r - Rc - r1)), 0.0
        Ca, Cb = 1.5 / pi * ap(r2)[0], cy + fL
        q = math.cosh(S0) - 1; Nlow = self.nvert(0.0, T)
        def ad(r):
            s = r - Rc; assert s >= S0
            f = math.exp(-c * (s - S0))
            return (2 * pi - pi * q * (2 - Ca)) * f, -pi * q * (4 - Cb - Nlow) * f
        res = []
        for A_ in ([ap] if start == 'plain' else [ap, ad]):
            y1 = A_(rf); y2 = A_(r2)
            A = 1.5 / pi * (y1[0] + (1 + wC) * y2[0])
            B = fw + 1.5 / pi * y1[1] + cy + (1 + wC) * (1.5 / pi * y2[1] + cy + fL)
            res.append((A, B, La, rf))
        return res
    def bound(self, start='plain', cst=9, tc=5.5, wC=2/11, wE=6/11, T1=12.0, T2=40.0, h=0.005):
        best = (math.inf, None); T = T1
        while T < T2:
            p = self.affine(T, start, wC, wE)
            if p:
                for A, B, La, rf in p:
                    if tc * A < 1:
                        a = (cst + tc * B) / (1 - tc * A)
                        if a < best[0]: best = (a, (T, La, rf, tc * A))
            T += h
        return math.log10(best[0]), best[1]
ROWS = [("C''", {}), ("K_near", dict(cst=3, tc=1.5, wC=0.0, wE=2/3)),
        ("C'", dict(cst=11, tc=49/6, wC=2/7, wE=26/49)), ("cone6", dict(cst=7, wC=6/11))]
if __name__ == '__main__':
    print("l=%.5f sigma=%.4f c=%.4f r1=%.4f Rc=%.4f" % (L, sigma, c, r1, Rc))
    cases = [("old ke=6 (check 11.442/11.228)", dict(mode='old', ke=6)),
             ("old ke=8 (sub-CX2 B, no fixes)", dict(mode='old', ke=8)),
             ("old ke=12 (E13 literal)", dict(mode='old', ke=12)),
             ("hyb (kc,ks)=(3,1)", dict(mode='hyb', kc=3, ks=1)),
             ("hyb (kc,ks)=(2,2)", dict(mode='hyb', kc=2, ks=2)),
             ("hyb (kc,ks)=(1,3) [fixed leg]", dict(mode='hyb', kc=1, ks=3))]
    for lab, kw in cases:
        ch = Chain(**kw)
        for st in ('plain', 'disk'):
            out = []
            for rl, rk in ROWS:
                b, info = ch.bound(start=st, **rk)
                out.append("%s %.3f (T*=%.2f)" % (rl, b, info[0]))
            print("%-32s %-5s beta=%.6f K1=%.4f | " % (lab, st, ch.beta, ch.K1) + " | ".join(out), flush=True)
