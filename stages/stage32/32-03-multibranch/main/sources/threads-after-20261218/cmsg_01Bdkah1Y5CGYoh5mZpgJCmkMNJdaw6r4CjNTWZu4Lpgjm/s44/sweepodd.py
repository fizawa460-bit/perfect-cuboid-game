import sys, time
from chi import *
for N in [int(x) for x in sys.argv[1:]]:
    t0=time.time(); worst=None; nv=0; n=0
    for nu in partitions(N):
        f=len(nu); t=f-1
        if 2*t>N: continue
        a=conn(totA,nu,t); d=conn(totD,nu,t); n+=1
        if a>d: nv+=1; print("VIOLATION",nu,a,d,flush=True)
        if d>0 and len(nu)>1:
            r=a/d
            if worst is None or r>worst[0]: worst=(float(r),nu)
    print("N",N,"classes",n,"viol",nv,"worst(f>1)",worst,round(time.time()-t0),"s",flush=True)
