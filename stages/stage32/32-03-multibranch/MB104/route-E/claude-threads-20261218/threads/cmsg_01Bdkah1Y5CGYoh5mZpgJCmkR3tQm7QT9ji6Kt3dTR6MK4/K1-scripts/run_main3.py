import sys, time; sys.path.insert(0, '.')
from chain3 import *
B = dict(tND=L2, FH=True, FD=True, Ct=True)
CFGS = {"K*2 (chain2 final)": dict(K='star', R=2.0),
        "(a) only: K*2 grad + translation w/o cosh": dict(K='star_a', R=2.0),
        "prof R=2, nonlinear uniform": dict(K='prof', R=2.0, nlprof=False),
        "prof R=2 (closed form)": dict(K='prof', R=2.0),
        "prof2 R=2 (two-ended, perp)": dict(K='prof2', R=2.0)}
labs = sys.argv[1].split('|'); rows = sys.argv[2].split(',')
for lab in labs:
    for row in rows:
        cf = Cfg(**B, **CFGS[lab]); t0 = time.time()
        v, info = scan_fast(row, cf); d = diagnostics(info, row, cf)
        print("%-44s %-7s %.4f  T=%.4f La=%.4f rf=%.4f tcA=%.4f s1=%.4g tau=%.3f | ND %.3f tmLa %.3f tmrf %.3f Rball %.3f T-seedT %.4f shellK %.3f W %.3f FHy-x-r %.1e FD %.4f (%.0fs)" % (
            lab, row, v, info['T'], info['La'], info['rf'], info['tcA'], info['s1'], info['tau'], d['slackND'], d['tm_La'], d['tm_rf'],
            d['Rball_min'], d['T-seedT'], d['shellK T-La-2log2'], d['W rf+tau<=La'], d['FH y_r-x-r'], d['FD coef wf/a_s'], time.time() - t0), flush=True)
