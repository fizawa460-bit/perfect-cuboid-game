"""[sub-Cterm] Loss breakdown of the audited 10.98 chain (kchainR = copy of chainS_rhof MODE two).
Each ingredient set to its ideal alone; gain = base - value."""
import math, kchainR as K
from multiprocessing import Pool
pi = math.pi
ROWS = [
 ("base", {}),
 ("c 0.4375 -> 0.5 (exp only)", dict(cexp=0.5)),
 ("c -> 0.6 (exp only)", dict(cexp=0.6)),
 ("c -> 1 (exp only)", dict(cexp=1.0)),
 ("label 5.5 -> 1.5 (tc only)", dict(row=dict(tc=1.5))),
 ("K_near row", dict(row=K.ROWS["K_near"])),
 ("start factor x1/2", dict(sfac=0.5)),
 ("start area -> 0", dict(sfac=0.0)),
 ("|C| term -> 0", dict(Cterm=0.0)),
 ("|C| term x1/2", dict(Cterm=0.5)),
 ("w_C 2/11 -> 0", dict(row=dict(wC=0.0))),
 ("R_c shift -> 0", dict(Rc=0.0)),
 ("N_L -> 0", dict(NL=0.0)),
 ("N_L x1/2", dict(NL=0.5)),
 ("L_F -> 0", dict(LF=0.0)),
 ("f_L -> 0", dict(fL=0.0)),
 ("fw -> 0", dict(fw=0.0)),
 ("rho_f + 1", dict(drf=1.0)),
 ("rho_f -> Lambda - l", dict(rf_to_La=True)),
 ("kappa_T - 1 (Lambda + 1)", dict(dLa=1.0)),
 ("eps0 0.13 -> 0.2", dict(eps0=0.2)),
 ("eps0 -> 0.235", dict(eps0=0.235)),
 ("eps0 -> 0.5", dict(eps0=0.5)),
 ("k_eff 8 -> 6", dict(kscale=0.75)),
 ("k_eff 8 -> 4", dict(kscale=0.5)),
 ("constant 9 -> 0", dict(row=dict(cst=0))),
 ("T >= R0 dropped", dict(seed=False)),
 ("floor: start->0 & |C|->0", dict(sfac=0.0, Cterm=0.0)),
]
def job(r):
    lab, kw = r; b, inf = K.run(**kw); return lab, b, inf
if __name__ == '__main__':
    with Pool(4) as p: res = p.map(job, ROWS)
    base = res[0][1]
    b, inf, d = K.run(detail=True)
    wc = 1 + 2/11
    print("base %.4f T*=%.3f La=%.3f rf=%.3f kT=%.3f 5.5A=%.3f B=%.3e" % (b, d['T'], d['La'], d['rf'], d['T']-d['La'], 5.5*d['A'], d['B']))
    print("  A parts (x5.5): y(rho_f) %.4f   (1+wC)|C| %.4f" % (5.5*1.5/pi*d['y1'][0], 5.5*wc*d['CA']))
    for k, v in [('fw', d['fw']), ('cy (L_F,N_L) x(1+(1+wC))', d['cy']*(1+wc)), ('f_L/2 x(1+wC)', 0.5*d['fL']*wc),
                 ('start B (neg)', 1.5/pi*d['y1'][1] + wc*d['CB'] - wc*(d['cy']+0.5*d['fL']))]:
        print("  B part %-28s %11.3e" % (k, v))
    print("%-30s %8s %7s %7s" % ("ingredient -> ideal (alone)", "log10a", "gain", "T*"))
    for lab, b, inf in res:
        print("%-30s %8.4f %7.3f %7.2f" % (lab, b, base - b, inf[0]))
