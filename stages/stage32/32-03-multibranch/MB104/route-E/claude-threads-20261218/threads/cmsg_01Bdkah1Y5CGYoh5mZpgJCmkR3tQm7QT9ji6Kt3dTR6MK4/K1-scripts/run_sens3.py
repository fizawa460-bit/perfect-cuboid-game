import sys; sys.path.insert(0, '.')
from chain3 import *
FINAL = dict(tND=L2, FH=True, FD=True, Ct=True, K='prof2', R=2.0)
row = "C''"
knobs = [("final", {}), ("|C| -> 0", dict(mul={'C': 0})), ("|C| x1/2", dict(mul={'C': 0.5})),
 ("alpha x1/2", dict(mul={'alpha': 0.5})), ("alpha x0.9", dict(mul={'alpha': 0.9})),
 ("L_F -> 0", dict(mul={'LF': 0})), ("fw -> 0", dict(mul={'fw': 0})),
 ("transport err x1/2", dict(mul={'err': 0.5})), ("transport err x0.1", dict(mul={'err': 0.1})), ("transport err x0.9", dict(mul={'err': 0.9})),
 ("eps0 x2", dict(mul={'eps0': 2})), ("rho_f +0.5", dict(mul={'drf': 0.5})), ("Lambda +0.5", dict(mul={'dLa': 0.5})),
 ("tc 5.5 -> 5", dict(mul={'tc': 5 / 5.5})), ("w_C -> 0", dict(mul={'wC': 0})), ("b2 -> 0", dict(mul={'b2': 0}))]
part = int(sys.argv[1]); n = int(sys.argv[2])
for k, (lab, kw) in enumerate(knobs):
    if k % n != part: continue
    kw2 = dict(FINAL); kw2.update({a: b for a, b in kw.items() if a != 'mul'}); kw2['mul'] = dict(kw.get('mul', {}))
    v, i = scan_fast(row, Cfg(**kw2))
    print("%-24s %.4f  gain %.3f  T=%.3f La=%.3f rf=%.3f ND %.3f shellK %.3f" % (lab, v, 8.6671 - v, i['T'], i['La'], i['rf'], i['T'] - i['rf'] - i['rg'] - 1 - L2, i['T'] - i['La'] - L2), flush=True)
