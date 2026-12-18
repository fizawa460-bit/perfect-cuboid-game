"""Variant: transport constants at the depths actually used (audit-CX2 (3), sharp.py): beta~, K1 at tau=7.2 and the
extra requirement T - rho_f - 2 >= 7.2.  On top of newchain (ii') + Lemma S."""
import math, newchain as NC
C = NC.C
class S(NC.N):
    def __init__(self, **kw):
        super().__init__(**kw)
        x = math.exp(-7.2); e = -0.5 * math.log(1 - 4 * x); self.beta = e / (2 * x); self.K1 = C.Kconst(e)
    def affine(self, T, start, wC, wE):
        p = super().affine(T, start, wC, wE)
        if p and T - p[0][3] - 2 < 7.2: return None
        return p
for lab, kw in [("sharp, no (ii')/S (check 11.350)", dict(half=False, lemS=False)), ("sharp + (ii') + S", {})]:
    ch = S(**kw)
    print(lab, " | ".join("%s %.4f (T*=%.2f)" % (rl, *(lambda r: (r[0], r[1][0]))(ch.bound(start='disk', **rk))) for rl, rk in C.ROWS), flush=True)
