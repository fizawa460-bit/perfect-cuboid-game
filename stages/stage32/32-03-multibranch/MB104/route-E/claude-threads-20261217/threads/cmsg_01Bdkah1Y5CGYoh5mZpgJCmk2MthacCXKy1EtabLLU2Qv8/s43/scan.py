from symcount import *
import sys,time
for p in map(int,sys.argv[1:]):
    t=time.time();m=(p-1)//2;bad=[]
    for r in range(m+1):
        for a in range(0,2*m-2*r+1,2):
            c=2*m-2*r-a
            if a>c or c%2: continue
            s=s_count(p,a,c,r)
            pred = (c<=m)
            if (s>0)!=pred: bad.append((a,c,r,s))
    print(p,"mismatch",bad,"%.1fs"%(time.time()-t),flush=True)
