"""Knob version of the audited CX2 chain (chain_copy.py = verbatim copy of CX2-scripts/audit/chain.py).
Default knobs reproduce hyb (kc,ks)=(3,1) disk C'' = 11.359.  Each knob = one ingredient of the chain."""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chain_copy as C
pi = math.pi
DEF = dict(cexp=None, sigLF=None, r1=None,      # decay rate c in the exponent; sigma in sigma*L_F; r1 (1-cone disc)
           kscale=1.0,                           # multiplies every area (k_eff 8 -> 4 : 0.5)
           NL=1.0, LF=1.0, fL=1.0, fw=1.0, Cterm=1.0,  # multiply N_L, L_F, f_L, fw, the whole (1+wC)|C| term
           Rc=C.Rc, sfac=1.0,                   # kite shift; extra factor on the (disk) start area
           dLa=0.0, drf=0.0, rf_to_La=False,     # Lambda+dLa (kappa_T - dLa), rho_f + drf, rho_f -> Lambda - l
           eps0=C.EPS0, seed=True, startNL=1.0)
class K(C.Chain):
    def __init__(self, **kn):
        super().__init__('hyb', kc=3, ks=1)
        self.k = dict(DEF); self.k.update(kn)
        self.ce = self.k['cexp'] or C.c
        self.sL = self.k['sigLF'] or C.sigma
        self.r1 = self.k['r1'] if self.k['r1'] is not None else C.r1
    # areas scaled
    def area_band(self, lo, hi): return self.k['kscale'] * super().area_band(lo, hi)
    def LFk(self, T0): return self.k['kscale'] * self.k['LF'] * super().LF(T0)
    def affine(self, T, start, wC, wE):
        k = self.k; L = C.L; Rc = k['Rc']; e0 = k['eps0']
        La = self.bis(lambda m: self.err(T, m, m) < L, 0.0, T)
        rf = self.bis(lambda m: self.err(T, m + 1, La) < e0 and T - m - 2 >= C.TAU, 0.0, T)
        La += k['dLa']
        if k['rf_to_La']: rf = La - L - 1e-6
        else: rf = min(rf + k['drf'], La - L - 1e-6)
        if (k['seed'] and T < self.seedT) or T - La / 2 - 1 < C.TAU or rf - Rc < self.r1: return None
        if (La - L) / 2 < 1 or self.err(T, (La - k['dLa'] - L) / 2 + 1, La - k['dLa']) >= e0: return None
        T0 = T - Rc
        cy = 1.5 / pi * (self.sL * self.LFk(T0) + pi * k['NL'] * self.nvert(T0, T))
        fw = k['fw'] * (self.nvert(0.0, L) + max(0.5, wE) * self.nvert(L, T))
        fL = k['fL'] * self.nvert(T - L, T)
        r2 = La - L; ce = self.ce; r1 = self.r1
        def ap(r): return 2 * pi * math.exp(-ce * (r - Rc - r1)), 0.0
        Ca, Cb = 1.5 / pi * ap(r2)[0], cy + fL
        q = math.cosh(C.S0) - 1; Nlow = k['startNL'] * self.nvert(0.0, T)
        def ad(r):
            s = r - Rc
            f = k['sfac'] * math.exp(-ce * (s - C.S0))
            return (2 * pi - pi * q * (2 - Ca)) * f, -pi * q * (4 - Cb - Nlow) * f
        y1 = ad(rf); y2 = ad(r2)
        Ct = k['Cterm']
        A = 1.5 / pi * (y1[0] + Ct * (1 + wC) * y2[0])
        B = fw + 1.5 / pi * y1[1] + cy + Ct * (1 + wC) * (1.5 / pi * y2[1] + cy + fL)
        self.last = dict(T=T, La=La, rf=rf, fw=fw, cy=cy, fL=fL, y1=y1, y2=y2, A=A, B=B,
                         NL=self.nvert(T0, T), LFt=1.5 / pi * self.sL * self.LFk(T0), Ct=Ct, wC=wC)
        return [(A, B, La, rf)]
def run(start='disk', row=None, **kn):
    ch = K(**kn); rk = dict(C.ROWS[0][1]); rk.update(row or {})
    return ch.bound(start=start, **rk)
if __name__ == '__main__':
    b, info = run(); print("default C'' disk %.4f T*=%.2f" % (b, info[0]))
    b, info = K().bound(start='disk', **C.ROWS[1][1]); print("K_near %.4f" % b)
