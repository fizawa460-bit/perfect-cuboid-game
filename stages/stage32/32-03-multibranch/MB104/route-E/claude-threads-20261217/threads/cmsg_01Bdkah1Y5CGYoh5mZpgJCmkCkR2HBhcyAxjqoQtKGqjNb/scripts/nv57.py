import sys
sys.path.insert(0,'/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk2MthacCXKy1EtabLLU2Qv8/s43')
from symcount import Ncon,ttyp
from math import factorial
n=int(sys.argv[1]);a=int(sys.argv[2]);m=(n-1)//2
q=tuple([4]*(m//2)+[1])
mus=tuple(sorted(x for x in (q,ttyp(n,a),ttyp(n,m-a)) if any(e>1 for e in x)))
v=Ncon(n,mus);print(n,a,m-a,v//factorial(n),(v//factorial(n))%2,flush=True)
