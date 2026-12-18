"""Cumulative idealisation of the audited 11.36 chain (diagnostic only)."""
import math, kchain as KC
steps = [("N_L -> 0", dict(NL=0.0)), ("L_F -> 0", dict(LF=0.0)), ("f_L -> 0", dict(fL=0.0)), ("fw -> 0", dict(fw=0.0)),
         ("k_eff 8 -> 4", dict(kscale=0.5)), ("|C| term -> 0", dict(Cterm=0.0)), ("rho_f -> Lambda-l", dict(rf_to_La=True)),
         ("R_c shift -> 0", dict(Rc=0.0)), ("c -> 1", dict(cexp=1.0)), ("label 5.5 -> 1.5", dict(row=dict(tc=1.5))),
         ("start area -> 0", dict(sfac=0.0)), ("T >= R0 dropped", dict(seed=False))]
kn = {}; b0 = KC.run()[0]; print("base %.3f" % b0)
for lab, d in steps:
    for k, v in d.items():
        if k == 'row': kn.setdefault('row', {}).update(v)
        else: kn[k] = v
    b, info = KC.run(**kn); print("%-22s %7.3f  (step %.3f, T*=%.2f)" % (lab, b, b0 - b, info[0])); b0 = b
for lab, d in [("A->0 only", dict(sfac=0.0)), ("A->0 and T>=R0 dropped", dict(sfac=0.0, seed=False))]:
    b, info = KC.run(**d); print("%-22s %7.3f T*=%.2f" % (lab, b, info[0]))
