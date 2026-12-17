import sys
sys.path.insert(0,'/mnt/project-files/audit2-scripts')
import hurw_ind as H
from symcount import s_count
from math import factorial
for p in map(int,sys.argv[1:]):
    m=(p-1)//2;out=[]
    for r in range(m+1):
        for a in range(0,m+1,2):
            c=2*m-2*r-a
            if c<a or c>m or c%2: continue
            v=H.Ncon(p,(m,m)+tuple(sorted((a,c,r,r))));N=v//factorial(p)
            s=s_count(p,a,c,r)
            out.append(("%d,%d|%d,%d"%(a,c,r,r),s,N,"s<N" if s<N else "s=N"))
    print(p,out,flush=True)
