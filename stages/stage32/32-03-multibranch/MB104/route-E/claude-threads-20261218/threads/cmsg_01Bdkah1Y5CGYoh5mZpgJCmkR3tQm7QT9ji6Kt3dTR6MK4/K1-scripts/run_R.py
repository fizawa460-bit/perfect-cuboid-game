import sys, time; sys.path.insert(0, '.')
from chain3 import *
base = dict(tND=L2, FH=True, FD=True, Ct=True, K=sys.argv[2] if len(sys.argv)>2 else 'prof')
for R in [float(x) for x in sys.argv[1].split(',')]:
    kw=dict(base); kw['R']=R
    v,i=scan("C''",Cfg(**kw)); print("R=%.2f %.4f T=%.4f La=%.4f rf=%.4f"%(R,v,i['T'],i['La'],i['rf']),flush=True)
