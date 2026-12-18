"""Loss breakdown of the audited 11.36 chain: each ingredient set to its ideal alone."""
import math, kchain as KC
C = KC.C; pi = math.pi; l10 = math.log10
base, info = KC.run(); T = info[0]
ch = KC.K(); ch.affine(T, 'disk', 2/11, 6/11); d = ch.last
print("base %.4f T*=%.2f La=%.3f rf=%.3f  5.5A=%.3f  B=%.3e" % (base, T, d['La'], d['rf'], 5.5 * d['A'], d['B']))
# B components (with (1+wC) multiplicity) and A components, at T*
wc = 1 + 2/11
parts = {'fw': d['fw'], 'L_F (cy, x(2+2/11))': d['LFt'] * (1 + wc), 'N_L (cy, x(2+2/11))': 1.5 * d['NL'] * (1 + wc),
         'f_L (x(1+2/11))': d['fL'] * wc, 'start B (neg)': 1.5 / pi * (d['y1'][1] + wc * d['y2'][1])}
for k, v in parts.items(): print("  B part %-22s %10.3e (log10 %.2f)" % (k, v, l10(abs(v))))
print("  A parts: y(rho_f) %.4f  (1+wC) y(La-l) %.4f" % (1.5/pi*d['y1'][0]*5.5, 1.5/pi*wc*d['y2'][0]*5.5))
rows = [
 ("c 0.4375 -> 0.5 (exp only)", dict(cexp=0.5)),
 ("c -> 0.6 (exp only)", dict(cexp=0.6)),
 ("c -> 1 (exp only)", dict(cexp=1.0)),
 ("c -> 1 (exp, sigma L_F, r1 consistent)", dict(cexp=1.0, sigLF=1.0, r1=math.asinh(1.0))),
 ("label 5.5 -> 1.5 (tc only)", dict(row=dict(tc=1.5))),
 ("K_near row (cst 3, tc 1.5, wC 0, wE 2/3)", dict(row=C.ROWS[1][1])),
 ("k_eff 8 -> 6", dict(kscale=0.75)),
 ("k_eff 8 -> 4", dict(kscale=0.5)),
 ("N_L -> 0", dict(NL=0.0)),
 ("N_L x 1/2", dict(NL=0.5)),
 ("L_F -> 0", dict(LF=0.0)),
 ("L_F x 1/2", dict(LF=0.5)),
 ("f_L -> 0", dict(fL=0.0)),
 ("f_L x 1/2", dict(fL=0.5)),
 ("fw -> 0", dict(fw=0.0)),
 ("|C| term -> 0", dict(Cterm=0.0)),
 ("w_C 2/11 -> 0", dict(row=dict(wC=0.0))),
 ("R_c shift -> 0 (exp and T0)", dict(Rc=0.0)),
 ("start factor 0.8045 -> 0.5x", dict(sfac=0.5)),
 ("start area -> 0", dict(sfac=0.0)),
 ("rho_f + 1", dict(drf=1.0)),
 ("rho_f -> Lambda - l", dict(rf_to_La=True)),
 ("kappa_T - 1 (Lambda + 1)", dict(dLa=1.0)),
 ("eps0 0.13 -> 0.2", dict(eps0=0.2)),
 ("eps0 -> 0.5", dict(eps0=0.5)),
 ("T >= R0 dropped", dict(seed=False)),
 ("constant 9 -> 0", dict(row=dict(cst=0))),
]
print("%-44s %8s %7s %6s" % ("ingredient -> ideal (alone)", "log10a", "gain", "T*"))
for lab, kn in rows:
    b, inf = KC.run(**kn)
    print("%-44s %8.3f %7.3f %6.2f" % (lab, b, base - b, inf[0]))
# floor: all non-label ideal => what is left
allideal = dict(sfac=0.0, NL=0.0, LF=0.0, fL=0.0, fw=0.0, Cterm=0.0)
for lab, kn in [("floor: A->0 (start->0) only", dict(sfac=0.0)),
                ("floor with tc 5.5: everything but fw", dict(sfac=0.0, NL=0.0, LF=0.0, fL=0.0, Cterm=0.0)),
                ("A->0, kscale 0.5", dict(sfac=0.0, kscale=0.5))]:
    b, inf = KC.run(**kn); print("%-44s %8.3f %7.3f %6.2f" % (lab, b, base - b, inf[0]))
