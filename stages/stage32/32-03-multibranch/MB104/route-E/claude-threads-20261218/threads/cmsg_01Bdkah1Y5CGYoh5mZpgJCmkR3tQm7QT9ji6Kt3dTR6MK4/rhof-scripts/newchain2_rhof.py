"""[sub-rhof copy of start2-scripts/newchain2.py; originals imported read-only from ../start2-scripts]
TRANSPORT = old | two_nosharp | two (see rhof.py).  Copy of breakdown2-scripts/newchain.py (audited CX2 chain + (ii') + Lemma S start) with an extra start family:
Lemma K (cluster/kite start, kgrid.json, x0.995).  Start: E(s2) <= 2 pi a - g(s2)|P|, |P| >= 2a+4-|C|-N_<T, Gronwall from s2.
Modes: 'S' = Lemma S grid only (reproduces 11.2626), 'K' = Lemma K grid, '2' = Lemma K + non-P member kites; combos."""
import math, json, os, sys
S2 = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "start2-scripts")
sys.path.insert(0, S2); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kchain as KC
import rhof
C = KC.C; pi = math.pi
here = S2
UG = {float(k): v for k, v in json.load(open(os.path.join(here, "ugrid.json"))).items()}
KG = {float(k): v for k, v in json.load(open(os.path.join(here, "kgrid.json"))).items()}
K2 = {float(k): v for k, v in json.load(open(os.path.join(here, "kgrid2.json"))).items()}   # clus2: + non-P member kites
class N(KC.K):
    def __init__(self, half=True, mode='SK', **kn):
        self.tr = kn.pop('tr', 'old')
        super().__init__(**kn); self.half, self.mode = half, mode
    def errA(self, T, s, La):
        if self.tr == 'old': return self.err(T, s, La)
        return rhof.err2(T, s, La, 0, sharp=(self.tr == 'two'), asinh=(self.tr == 'two'))
    def errV(self, T, s, La):
        if self.tr == 'old': return self.err(T, s, La)
        return rhof.err2(T, s, La, 1, sharp=(self.tr == 'two'), asinh=(self.tr == 'two'))
    def affine(self, T, start, wC, wE):
        L = C.L; Rc = self.k['Rc']; e0 = self.k['eps0']
        La = self.bis(lambda m: self.errA(T, m, m) < L, 0.0, T)
        rf = self.bis(lambda m: self.errV(T, m + 1, La) < e0 and T - m - 2 >= C.TAU, 0.0, T)
        if T < self.seedT or T - La / 2 - 1 < C.TAU or rf - Rc < self.r1 or rf + L >= La: return None
        if (La - L) / 2 < 1 or self.errV(T, (La - L) / 2 + 1, La) >= e0: return None
        T0 = T - Rc; ce = self.ce
        cy = 1.5 / pi * (self.sL * self.LFk(T0) + pi * self.nvert(T0, T))
        fw = self.nvert(0.0, L) + max(0.5, wE) * self.nvert(L, T)
        fL = (0.5 if self.half else 1.0) * self.nvert(T - L, T)
        r2 = La - L
        Ca, Cb = 1.5 / pi * 2 * pi * math.exp(-ce * (r2 - Rc - self.r1)), cy + fL
        Nlow = self.nvert(0.0, T)
        starts = [(C.S0, pi * (math.cosh(C.S0) - 1))]
        if 'S' in self.mode: starts += list(UG.items())
        if 'K' in self.mode: starts += list(KG.items())
        if '2' in self.mode: starts += list(K2.items())
        out = []
        for s1, u in starts:
            if rf - Rc < s1: continue          # Gronwall only forward from s1 (r - Rc >= s1)
            f1 = math.exp(-ce * (rf - Rc - s1)); f2 = math.exp(-ce * (r2 - Rc - s1))
            y1 = ((2 * pi - u * (2 - Ca)) * f1, -u * (4 - Cb - Nlow) * f1)
            y2 = ((2 * pi - u * (2 - Ca)) * f2, -u * (4 - Cb - Nlow) * f2)
            A = 1.5 / pi * (y1[0] + (1 + wC) * y2[0])
            B = fw + 1.5 / pi * y1[1] + cy + (1 + wC) * (1.5 / pi * y2[1] + cy + fL)
            out.append((A, B, La, rf, s1))
        return out
    def bound(self, start='disk', cst=9, tc=5.5, wC=2/11, wE=6/11, T1=12.0, T2=40.0, h=0.005):
        best = (math.inf, None); T = T1
        while T < T2:
            p = self.affine(T, start, wC, wE)
            if p:
                for A, B, La, rf, s1 in p:
                    if tc * A < 1:
                        a = (cst + tc * B) / (1 - tc * A)
                        if a < best[0]: best = (a, (T, La, rf, tc * A, s1))
            T += h
        return math.log10(best[0]), best[1]
if __name__ == '__main__':
    for tr in ('old', 'two_nosharp', 'two'):
        for lab, kw in [("(ii')+S (11.2626 chain)", dict(mode='S')), ("(ii')+S+K+K2 [final 11.1226]", dict(mode='SK2'))]:
            ch = N(tr=tr, **kw); res = []
            for rl, rk in C.ROWS:
                b, info = ch.bound(**rk); res.append("%s %.4f (T*=%.2f La=%.3f rf=%.3f)" % (rl, b, info[0], info[1], info[2]))
            print("[%s] %-30s " % (tr, lab) + " | ".join(res), flush=True)
