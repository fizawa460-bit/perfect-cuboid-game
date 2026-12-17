import sys
sys.path.insert(0,'/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk2MthacCXKy1EtabLLU2Qv8/s43')
from symcount import Ncon,typ
from math import factorial
p=int(sys.argv[1]);m=(p-1)//2
for ks in sys.argv[2:]:
    k=list(map(int,ks.split(',')))
    mus=tuple(typ(p,x) for x in [m,m]+k)
    print(p,k,Ncon(p,mus)//factorial(p),flush=True)
