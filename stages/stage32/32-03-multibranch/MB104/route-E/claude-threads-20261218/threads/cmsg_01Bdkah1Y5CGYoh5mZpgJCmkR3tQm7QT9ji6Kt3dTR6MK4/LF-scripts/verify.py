import numpy as np, math, sys
from hyp import *
from hull2 import build, excess
x=float(sys.argv[1]); LQ=int(sys.argv[2])
P=list(np.load(sys.argv[3] if len(sys.argv)>3 else "cfg.npy"))
q=np.array([0,0,1.])
H=[halfturn(p) for p in P]
M=np.eye(3)
for h in H: M=M@h
A,B,ell=axis(M)
Qn=np.array([W@q for W in build(P,LQ)])
best=(-9,None)
for i in range(4001):
    t=-ell/2+ell*i/4000
    z=axis_point(A,B,t)
    e=excess(z,Qn,x)
    if e>best[0]: best=(e,t)
print("LQ=%d orbit=%d transl=%.4f max excess along boundary axis=%.5f"%(LQ,len(Qn),ell,best[0]))
