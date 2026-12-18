# Auditor's chain: non-transport parts from chain2 (identical in chain3, see diff), transport replaced by
# trf.E (independent, sharpX monotone majorant) and rotation coefficient rho(top)*(1+DELTA) (cell-verified separately).
import sys, math, time
sys.path.insert(0, '/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4/K1-scripts')
import chain3 as c3, trf
from math import sinh
SAFE = 1 + 1e-6; DELTA = float(sys.argv[2]) if len(sys.argv) > 2 else 1e-4
def direct(T, L, d, cf): return SAFE * trf.E(T, L, d, R=cf.R, sharpX=True) * cf.m('err')
def rotcoef(T, top, cf, grid=0):
    E = direct(T, top, 0, cf)
    if E >= c3.ELL: return math.inf, E
    return (1 + DELTA) * sinh(E / 2) / sinh(top), E
c3.direct = direct; c3.rotcoef = rotcoef
if __name__ == '__main__':
    rows = sys.argv[1].split(',')
    for row in rows:
        cf = c3.Cfg(K='prof2', R=2.0, tND=c3.L2, FH=True, FD=True, Ct=True); t0 = time.time()
        v, info = c3.scan_fast(row, cf); dg = c3.diagnostics(info, row, cf)
        print("%-7s %.4f T=%.4f La=%.4f rf=%.4f tcA=%.4f s1=%.3g tau=%.3f | ND %.3f shellK %.3f Rball %.3f T-seedT %.4f (%.0fs)" % (
            row, v, info['T'], info['La'], info['rf'], info['tcA'], info['s1'], info['tau'], dg['slackND'], dg['shellK T-La-2log2'], dg['Rball_min'], dg['T-seedT'], time.time() - t0), flush=True)
