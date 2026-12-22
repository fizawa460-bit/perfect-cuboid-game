import sys,time
a=int(sys.argv[2]); ds=list(map(int,sys.argv[3:]))
sys.argv=sys.argv[:2]
import fast61 as f
from math import factorial
PR=f.PR
for d in ds:
    m=(d-1)//2; r=m-a; t=time.time()
    q=tuple([4]*(m//2)+[1])
    v=f.Ncon(d,(q,q,f.typ(d,a),f.typ(d,r)))*pow(factorial(d)%PR,-1,PR)%PR
    print(d,v,round(time.time()-t,1),flush=True)
