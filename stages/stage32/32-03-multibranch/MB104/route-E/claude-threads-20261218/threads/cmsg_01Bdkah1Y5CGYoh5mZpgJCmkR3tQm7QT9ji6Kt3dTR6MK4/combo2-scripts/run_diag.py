import sys; sys.path.insert(0, sys.argv[1])
import chain2 as C
from chain2 import *
FINAL = dict(K='star', R=2.0, tND=L2, FH=True, FD=True, Ct=True)
for row in ROWS:
    cf = Cfg(**FINAL); v, i = scan(row, cf); d = diagnostics(i, row, cf)
    print(row, "%.4f" % v, {k: (round(x, 6) if isinstance(x, float) else x) for k, x in d.items()})
    T = i['T']
    print("   b1=%.3e b2(Ct)=%.3e b2(old)=%.3e LF+8pi=%.3e fw_FH=%.3e fw_old=%.3e Nlow_FH=%.3e Nlow_old=%.3e" % (
        bandD(T-RC, T), bandD(T-2, T), bandD(T-ELL-RC, T), LF(T)+8*pi,
        (1-max(.5,ROWS[row][3]))*nv(0,ELL)+max(.5,ROWS[row][3])*nFH(T,0.8), nv(0,ELL)+max(.5,ROWS[row][3])*nv(ELL,T), nFH(T,HL), nv(0,T)))
# K_near without the seedT floor (how much the pin costs)
C.P['RSEED'] = 8.0
v, i = scan("K_near", Cfg(**FINAL)); print("K_near if T>=seedT were absent: %.4f at T=%.4f" % (v, i['T']))
