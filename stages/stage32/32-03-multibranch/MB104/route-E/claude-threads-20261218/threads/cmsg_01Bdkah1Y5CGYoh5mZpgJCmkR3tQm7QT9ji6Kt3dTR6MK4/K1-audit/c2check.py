import sys
sys.path.insert(0, '/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4/combo2-scripts')
import chain2 as c2
cf = c2.Cfg(K='star', R=2.0, tND=c2.L2, FH=True, FD=True, Ct=True, mul={'err': 0.1})
v, info = c2.scan("C''", cf); d = c2.diagnostics(info, "C''", cf)
print("chain2 err x0.1: %.4f T=%.3f La=%.3f shellK T-La-2log2 = %.3f" % (v, info['T'], info['La'], d['shellK T-La-2log2']))
