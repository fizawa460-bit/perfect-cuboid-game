import sys,time
sys.path.insert(0,'/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk2MthacCXKy1EtabLLU2Qv8/s43')
sys.setrecursionlimit(10000)
from symcount import Ncon,typ
from math import factorial
p=13;m=6;o=typ(p,m);a=int(sys.argv[1]);r=m-a
t=time.time()
mus=tuple(sorted([o,o,typ(p,a),typ(p,a),typ(p,r),typ(p,r)]))
v=Ncon(p,mus);print(p,a,r,"N",v//factorial(p),"t",round(time.time()-t),flush=True)
