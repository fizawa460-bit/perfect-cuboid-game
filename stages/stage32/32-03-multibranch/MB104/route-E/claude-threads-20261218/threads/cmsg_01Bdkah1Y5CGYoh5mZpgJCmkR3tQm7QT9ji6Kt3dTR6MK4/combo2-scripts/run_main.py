import sys, math, time; sys.path.insert(0, sys.argv[1])
from chain2 import *
cfgs = [("base a+b+c (old K, tau*=5)", dict()),
        ("FH+FD+Ct only", dict(FH=True, FD=True, Ct=True)),
        ("K*(R=1)+ND", dict(K='star', R=1.0, tND=L2)),
        ("K*(R=2)+ND", dict(K='star', R=2.0, tND=L2)),
        ("K*2+ND +FH", dict(K='star', R=2.0, tND=L2, FH=True)),
        ("K*2+ND +FH+FD", dict(K='star', R=2.0, tND=L2, FH=True, FD=True)),
        ("K*2+ND +FH+FD+Ct", dict(K='star', R=2.0, tND=L2, FH=True, FD=True, Ct=True)),
        ("K*1+ND +FH+FD+Ct", dict(K='star', R=1.0, tND=L2, FH=True, FD=True, Ct=True)),
        ("K*2+ND +Ct", dict(K='star', R=2.0, tND=L2, Ct=True))]
rows = sys.argv[2].split(',') if len(sys.argv) > 2 else list(ROWS)
for lab, kw in cfgs:
    for row in rows:
        cf = Cfg(**kw); t0 = time.time()
        v, info = scan(row, cf)
        d = diagnostics(info, row, cf)
        print("%-28s %-7s %.4f  T=%.4f La=%.4f rf=%.4f tcA=%.4f s1=%.4g tau=%.3f | ND %.3f tmLa %.3f tmrf %.3f Rball %.3f T-seedT %.4f shellK %.3f W %.3f%s" % (
            lab, row, v, info['T'], info['La'], info['rf'], info['tcA'], info['s1'], info['tau'],
            d['slackND'], d['tm_La'], d['tm_rf'], d['Rball_min'], d['T-seedT'], d['shellK T-La-2log2'], d['W rf+tau<=La'],
            (" FHy-x-r %.3f FD %.4f" % (d['FH y_r-x-r'], d['FD coef wf/a_s'])) if cf.FH else ""), flush=True)
