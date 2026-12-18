import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from indepR import *
ROWS = [("C''", {}), ("K_near", dict(cst=3, tc=1.5, wC=0.0, wE=2/3)), ("C'", dict(cst=11, tc=49/6, wC=2/7, wE=26/49)), ("cone6", dict(cst=7, wC=6/11))]
for two in (False, True):
    for rl, rk in ROWS:
        b, info = chain(two, h=0.005, **rk)
        print("two" if two else "old", rl, "%.4f" % b, "T*=%.3f La=%.3f rf=%.3f kT=%.3f" % (info[0], info[1], info[2], info[0] - info[1]), flush=True)
