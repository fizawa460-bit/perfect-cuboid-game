import sys,time
a=int(sys.argv[2]); ds=list(map(int,sys.argv[3:]))
sys.argv=sys.argv[:2]
import fast61 as f
from math import factorial
PR=f.PR
for d in ds:
    m=(d-1)//2; r=m-a; t=time.time(); o=f.typ(d,m)
    v=f.Ncon(d,(o,o,o,f.typ(d,r),f.typ(d,a)))*pow(factorial(d)%PR,-1,PR)%PR
    print(d,v,round(time.time()-t,1),flush=True)
