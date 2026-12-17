import sys
from fastN import s_alt,s_adj
a=int(sys.argv[1]); ds=list(map(int,sys.argv[2:]))
for d in ds:
    m=(d-1)//2; r=m-a
    if r<=a: continue
    print(d,a,r,s_adj(d,a,r),s_alt(d,a,r),flush=True)
