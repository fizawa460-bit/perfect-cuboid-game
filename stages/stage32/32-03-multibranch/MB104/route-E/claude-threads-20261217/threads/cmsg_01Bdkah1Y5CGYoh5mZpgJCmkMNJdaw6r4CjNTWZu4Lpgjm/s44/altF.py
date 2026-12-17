import sys,time
sys.path.insert(0,'/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk2MthacCXKy1EtabLLU2Qv8/s43')
sys.setrecursionlimit(10000)
from symcount import s_count
from math import factorial as f, comb
for p in map(int,sys.argv[1:]):
    m=(p-1)//2
    for a in range(1,m):
        r=m-a
        F=p*p*(f(m+a)//(f(r)*f(2*a+1)))*(f(m+r)//(f(a)*f(2*r+1)))
        t=time.time()
        s=max(s_count(p,a,a,r),s_count(p,r,r,a))
        print(p,a,r,"s_alt",s,"F",F,"s/F",round(s/F,4),"C-1",comb(m,a)-1,"t",round(time.time()-t,1),flush=True)
