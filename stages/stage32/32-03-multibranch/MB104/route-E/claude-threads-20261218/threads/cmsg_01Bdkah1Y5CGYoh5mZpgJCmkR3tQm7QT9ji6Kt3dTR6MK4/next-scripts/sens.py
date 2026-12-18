# Full sensitivity table on chain4 (= chain3 prof2 R=2 + audit-K1 safe fixes). All constraints (shellK, ND, seedT, W,
# path depth tau*, rho_f+l<=Lambda, ...) stay enforced inside at4.  Usage: python3 sens.py ROW
import sys, math
from multiprocessing import Pool
KN = [("final", {}),
 ("tc x1/2", dict(mul={'tc': .5})), ("tc -> 1.5 (K_near coef)", dict(mul={'tc': 1.5/5.5})), ("tc 5.5->5", dict(mul={'tc': 5/5.5})),
 ("cst -> 0", dict(mul={'cst': 0})), ("w_C -> 0", dict(mul={'wC': 0})), ("w_C x1/2", dict(mul={'wC': .5})),
 ("alpha x1/2", dict(mul={'alpha': .5})), ("|C| -> 0", dict(mul={'C': 0})), ("|C| x1/2", dict(mul={'C': .5})),
 ("start be (u*N_low) -> 0", dict(mul={'be': 0})), ("start be x1/2", dict(mul={'be': .5})), ("N_low -> 0", dict(mul={'Nlow': 0})),
 ("transport err x1/2", dict(mul={'err': .5})), ("transport err x0.1", dict(mul={'err': .1})),
 ("rotation only x1/2", dict(mul={'rot': .5})), ("rotation only -> 0", dict(mul={'rot': 1e-9})),
 ("eps0 x2", dict(mul={'eps0': 2})), ("eps0 x1/2", dict(mul={'eps0': .5})),
 ("rho_f +0.5", dict(mul={'drf': .5})), ("Lambda +0.5", dict(mul={'dLa': .5})),
 ("L_F -> 0", dict(mul={'LF': 0})), ("L_F x1/2", dict(mul={'LF': .5})), ("8pi in K -> 0", dict(mul={'K8': 0})),
 ("b1 -> 0", dict(mul={'b1': 0})), ("b1 x1/2", dict(mul={'b1': .5})), ("b2 -> 0", dict(mul={'b2': 0})), ("b2 x1/2", dict(mul={'b2': .5})),
 ("fw -> 0", dict(mul={'fw': 0})), ("fw x1/2", dict(mul={'fw': .5})), ("FD credit -> 0 (worse)", dict(mul={'fwD': 0})),
 ("y coef 3/2pi x1/2", dict(mul={'y': .5})), ("e(2) x2", dict(E2=2 * 2.055543)),
 ("|C| start offset 2 -> 0", dict(mul={'sCoff': 0})),
 ("c 0.4375 -> 0.5 (sharp)", dict(glob={'CDEC': .5})), ("R_c x1/2 (sharp)", dict(glob={'RC': 0.860706304163781 / 2})),
 ("tau* 5 -> 2.5", dict(glob={'TAUSTAR': 2.5})), ("R_seed x1/2 (seedT)", dict(RSEED=10.78 / 2)),
 ("ND off", dict(tND=-1e9)), ("shellK off", dict(shellK=False)),
]
def run(args):
    row, (lab, kw) = args
    import chain4 as C4, chain3 as c3
    from math import asinh
    for k, v in kw.get('glob', {}).items():
        setattr(c3, k, v); setattr(C4, k, v)
        if k == 'CDEC': c3.R1 = C4.R1 = asinh(v)
    if 'RSEED' in kw: c3.P['RSEED'] = kw['RSEED']
    d = dict(C4.FINAL); d.update({a: b for a, b in kw.items() if a not in ('mul', 'glob', 'RSEED')}); d['mul'] = dict(kw.get('mul', {}))
    cf = C4.Cfg(**d)
    v, i = c3.scan_fast(row, cf)
    if i is None: return (lab, v, None)
    T, La, rf, rg, tau = i['T'], i['La'], i['rf'], i['rg'], i['tau']
    sl = dict(ND=T - rf - rg - 1 - C4.L2, shellK=T - La - C4.L2, seedT=T - c3.seedT(), W=La - rf - tau,
              tmLa=T - La / 2 - 1 - c3.TAUSTAR, rfl=La - rf - C4.ELL)
    return (lab, v, dict(T=T, La=La, rf=rf, s1=i['s1'], tau=tau, tcA=i['tcA'], **sl))
if __name__ == '__main__':
    row = sys.argv[1]
    with Pool(4) as p: res = p.map(run, [(row, k) for k in KN])
    base = res[0][1]
    print("row %s  base %.4f" % (row, base))
    print("%-28s %8s %7s | %7s %7s %7s %6s | slack: %6s %6s %6s %6s %6s" % ('knob', 'log10', 'gain', 'T*', 'Lambda', 'rho_f', 'tcA', 'ND', 'shellK', 'seedT', 'W', 'path'))
    for lab, v, i in res:
        if i is None: print("%-28s infeasible" % lab); continue
        print("%-28s %8.4f %7.3f | %7.3f %7.3f %7.3f %6.3f | %6.3f %6.3f %6.3f %6.3f %6.3f" % (lab, v, base - v, i['T'], i['La'], i['rf'], i['tcA'],
              i['ND'], i['shellK'], i['seedT'], i['W'], i['tmLa']))
