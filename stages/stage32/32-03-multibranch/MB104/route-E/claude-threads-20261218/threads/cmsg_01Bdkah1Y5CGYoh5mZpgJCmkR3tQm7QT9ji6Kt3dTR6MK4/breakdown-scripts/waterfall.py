"""Cumulative breakdown 13.65 -> floor: switch ingredients to their ideal values one after another (bd.py)."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bd
steps = [("audited chain", {}),
         ("+ island term 0", dict(island=False)),
         ("+ cone loss wC 2/11 -> 0", dict(wC=0.0)),
         ("+ floor-layer terms F, 2f_L, L_F -> 0", dict(Fsrc=0.0, fL=0.0, floorL=0.0)),
         ("+ transport: kappa_T-1, rho_f -> Lam-l", dict(dkap=1.0, drf=50.0)),
         ("+ start factor 1+16/5 -> 1", dict(KF=0.0)),
         ("+ renewal lam -> ~c (K'' x 1/2)", dict(Kscale=0.5)),
         ("+ c -> 1", dict(c=1.0)),
         ("+ c -> inf (no area term)", dict(c='inf')),
         ("+ label 5.5 -> 1.5 (K_near row)", dict(tc=1.5, cst=3, wE=2/3)),
         ]
kw = {}
prev = None
for lab, d in steps:
    kw.update(d)
    b, T = bd.bound(**kw)
    print("%-42s %.3f (T*=%.1f)  step %s" % (lab, b, T, "" if prev is None else "%.3f" % (prev - b)), flush=True)
    prev = b
# floors
import math as m
S = bd.S
print("old floor 7 + 5.5*11*4N_v(R0) = %.3f" % m.log10(7 + 5.5 * 11 * 4 * m.exp(S.logNv(S.ch['R0']))))
P = dict(bd.DEF); bd.setup(P)
T0 = S.ch['R0']
while not S.checkT(T0): T0 += 0.01
for lab, tc, cst, wE in (("C''", 5.5, 9, 6/11), ("K_near", 1.5, 3, 2/3)):
    vals = []
    for i in range(400):
        T = T0 + 0.1 * i; d = bd.M.pre(T, 6)
        if d is None: continue
        fw = bd.lse(d['nv0'], m.log(max(.5, wE)) + d['lay']); vals.append((fw, T))
    fw, T = min(vals)
    print("current-chain floor (%s, only depth<T vertices, T=%.2f): %.3f" % (lab, T, m.log10(cst + tc * m.exp(fw))))
