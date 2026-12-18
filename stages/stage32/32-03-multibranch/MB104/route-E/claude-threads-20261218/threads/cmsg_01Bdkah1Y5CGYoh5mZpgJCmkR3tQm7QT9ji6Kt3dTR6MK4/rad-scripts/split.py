import sys; sys.path.insert(0, '.')
from chain3_orig import *
cf = Cfg(tND=L2, FH=True, FD=True, Ct=True, K='prof2', R=2.0)
T = 13.6579; La = 11.2519; rf = 9.0083; rg = 1.2
top = max(La, SEEDMAX); rc, E = rotcoef(T, top, cf)
for lab, s, d in (("Lambda", La, 0), ("rho_f+rg", rf + rg, rg)):
    dr = direct(T, s, d, cf); rot = 2 * asinh(rc * sinh(s))
    print("%-9s L=%.4f direct=%.5f rot=%.5f total=%.5f  rot share %.3f" % (lab, s, dr, rot, dr + rot, rot / (dr + rot)))
print("E(top)=%.5f rc=%.3e" % (E, rc))
# local log-slope of err in s at rho_f+rg
for s in (rf + rg - 0.05, rf + rg, rf + rg + 0.05):
    print(s, err(T, s, La, rg, cf))
