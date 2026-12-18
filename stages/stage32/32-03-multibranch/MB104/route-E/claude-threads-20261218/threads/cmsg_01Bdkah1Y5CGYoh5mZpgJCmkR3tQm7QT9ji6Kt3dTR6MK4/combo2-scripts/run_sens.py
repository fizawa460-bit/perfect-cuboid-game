import sys, math; sys.path.insert(0, sys.argv[1])
import chain2 as C
from chain2 import *
FINAL = dict(K='star', R=2.0, tND=L2, FH=True, FD=True, Ct=True)
row = sys.argv[2] if len(sys.argv) > 2 else "C''"
v0, i0 = scan(row, Cfg(**FINAL))
print("final %s %.4f T=%.4f La=%.4f rf=%.4f tcA=%.4f" % (row, v0, i0['T'], i0['La'], i0['rf'], i0['tcA']))
knobs = [
 ("|C| bound -> 0", dict(mul={'C': 0})), ("|C| bound x1/2", dict(mul={'C': 0.5})),
 ("start alpha x1/2", dict(mul={'alpha': 0.5})), ("start alpha x0.9", dict(mul={'alpha': 0.9})),
 ("L_F -> 0", dict(mul={'LF': 0})), ("L_F x1/2", dict(mul={'LF': 0.5})),
 ("fw -> 0", dict(mul={'fw': 0})), ("b2 -> 0", dict(mul={'b2': 0})), ("b1 -> 0", dict(mul={'b1': 0})),
 ("N_low -> 0", dict(mul={'Nlow': 0})),
 ("K1/transport err x1/2", dict(mul={'err': 0.5})), ("K1/transport err x0.1", dict(mul={'err': 0.1})),
 ("eps0 -> 0.57 cap", dict(eps_override=0.999 * 0.57)), ("eps0 x2", dict(mul={'eps0': 2})),
 ("rho_f +0.5", dict(mul={'drf': 0.5})), ("Lambda +0.5", dict(mul={'dLa': 0.5})),
 ("tc 5.5 -> 5", dict(mul={'tc': 5 / 5.5})), ("w_C -> 0", dict(mul={'wC': 0})), ("const 9 -> 0", dict(mul={'cst': 0})),
 ("e(2) -> 2.066434 (h_sym, audit-NL)", dict(E2=2.066434)), ("e(2) -> 2pi/3", dict(E2=2 * pi / 3)),
]
for lab, kw in knobs:
    kw2 = dict(FINAL); m = dict(kw.get('mul', {})); kw2.update({k: v for k, v in kw.items() if k != 'mul'}); kw2['mul'] = m
    v, i = scan(row, Cfg(**kw2))
    print("%-42s %.4f  gain %.3f   T=%.3f La=%.3f rf=%.3f" % (lab, v, v0 - v, i['T'], i['La'], i['rf']), flush=True)
# R_seed exact (only matters for pinned rows)
C.P['RSEED'] = 10.7724
v, i = scan(row, Cfg(**FINAL)); print("%-42s %.4f  gain %.3f   T=%.4f" % ("R_seed 10.78 -> 10.7724 (audit-st recompute)", v, v0 - v, i['T']))
C.P['RSEED'] = 10.78
# FH radius choices
for rfh, rN in ((0.79, HL), (0.79, 0.79), (0.78, 0.78), (0.80, 0.80)):
    kw2 = dict(FINAL); kw2.update(rfh=rfh, rN=rN)
    v, i = scan(row, Cfg(**kw2)); print("FH r_fw=%.2f r_Nlow=%.4f  %.4f  gain %.4f" % (rfh, rN, v, v0 - v))
