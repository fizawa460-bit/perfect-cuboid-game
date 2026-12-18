import sys
from chi import *
for N in [int(x) for x in sys.argv[1:]]:
    W={}
    for nu in partitions(N):
        f=len(nu); t=f-1
        if 2*t>N or f<2: continue
        a=conn(totA,nu,t); d=conn(totD,nu,t)
        r=a/d
        if f not in W or r>W[f][0]: W[f]=(r,nu)
    print(N,{f:(float(r),nu) for f,(r,nu) in sorted(W.items())},flush=True)
