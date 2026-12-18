import sys; sys.path.insert(0, sys.argv[1] if len(sys.argv)>1 else '.')
from chain2 import *
FINAL = dict(K='star', R=2.0, tND=L2, FH=True, FD=True, Ct=True)
for lam in (1.0, 0.75, 0.5, 0.25, 0.1, 0.0):
    out=[]
    for row in ("C''","K_near","C'","cone6"):
        v,i=scan(row,Cfg(lamF=lam,**FINAL)); out.append("%s %.4f (T=%.3f)"%(row,v,i['T']))
    print("lamF=%.2f  "%lam+"  ".join(out),flush=True)
