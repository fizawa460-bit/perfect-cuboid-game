"""Audited CX2 chain + (ii') |C| <= y(Lambda-l) + f_L/2 [audit-breakdown (ii') PASS] + Lemma S (start from triangle
sectors with the link-pattern lemma; Grönwall from s1, E(s1) <= 2 pi a - u*(s1)|P|).  u*(s) from ugrid.json (x0.995)."""
import math, json, os, kchain as KC
C = KC.C; pi = math.pi
UG = {float(k): v for k, v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ugrid.json"))).items()}
class N(KC.K):
    def __init__(self, half=True, lemS=True, **kn):
        super().__init__(**kn); self.half, self.lemS = half, lemS
    def affine(self, T, start, wC, wE):
        L = C.L; Rc = self.k['Rc']; e0 = self.k['eps0']
        La = self.bis(lambda m: self.err(T, m, m) < L, 0.0, T)
        rf = self.bis(lambda m: self.err(T, m + 1, La) < e0 and T - m - 2 >= C.TAU, 0.0, T)
        if T < self.seedT or T - La / 2 - 1 < C.TAU or rf - Rc < self.r1 or rf + L >= La: return None
        if (La - L) / 2 < 1 or self.err(T, (La - L) / 2 + 1, La) >= e0: return None
        T0 = T - Rc; ce = self.ce; r1 = self.r1
        cy = 1.5 / pi * (self.sL * self.LFk(T0) + pi * self.nvert(T0, T))
        fw = self.nvert(0.0, L) + max(0.5, wE) * self.nvert(L, T)
        fL = (0.5 if self.half else 1.0) * self.nvert(T - L, T)
        r2 = La - L
        Ca, Cb = 1.5 / pi * 2 * pi * math.exp(-ce * (r2 - Rc - r1)), cy + fL     # plain start, |C| <= Ca a + Cb
        Nlow = self.nvert(0.0, T)
        starts = [(C.S0, pi * (math.cosh(C.S0) - 1))] + ([(s, u) for s, u in UG.items()] if self.lemS else [])
        best = None
        for s1, u in starts:
            def ad(r):
                f = math.exp(-ce * (r - Rc - s1))
                return (2 * pi - u * (2 - Ca)) * f, -u * (4 - Cb - Nlow) * f
            y1, y2 = ad(rf), ad(r2)
            A = 1.5 / pi * (y1[0] + (1 + wC) * y2[0])
            B = fw + 1.5 / pi * y1[1] + cy + (1 + wC) * (1.5 / pi * y2[1] + cy + fL)
            if best is None or A < best[0] - 1e-15 or (abs(A - best[0]) < 1e-15 and B < best[1]): best = (A, B, La, rf, s1)
        self.s1 = best[4]
        # return all candidates is unnecessary: A dominates; also return the s0 one so bound() takes the min
        out = [best[:4]]
        for s1, u in starts[:1]:
            f = lambda r: math.exp(-ce * (r - Rc - s1))
            y1 = ((2 * pi - u * (2 - Ca)) * f(rf), -u * (4 - Cb - Nlow) * f(rf)); y2 = ((2 * pi - u * (2 - Ca)) * f(r2), -u * (4 - Cb - Nlow) * f(r2))
            out.append((1.5 / pi * (y1[0] + (1 + wC) * y2[0]), fw + 1.5 / pi * y1[1] + cy + (1 + wC) * (1.5 / pi * y2[1] + cy + fL), La, rf))
        return out
if __name__ == '__main__':
    for lab, kw in [("check: no (ii'), no S", dict(half=False, lemS=False)), ("(ii') only", dict(lemS=False)),
                    ("Lemma S only", dict(half=False)), ("(ii') + Lemma S", {})]:
        ch = N(**kw); res = []
        for rl, rk in C.ROWS:
            b, info = ch.bound(start='disk', **rk); res.append("%s %.4f (T*=%.2f)" % (rl, b, info[0]))
        ch.affine(N(**kw).bound(start='disk')[1][0], 'disk', 2/11, 6/11)
        print("%-24s " % lab + " | ".join(res) + "  s1*=%.3f" % ch.s1, flush=True)
