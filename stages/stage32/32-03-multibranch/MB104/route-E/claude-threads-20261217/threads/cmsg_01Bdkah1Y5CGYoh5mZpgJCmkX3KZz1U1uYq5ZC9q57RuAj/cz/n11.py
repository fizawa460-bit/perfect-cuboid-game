import sys
sys.path.insert(0,'/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk2MthacCXKy1EtabLLU2Qv8/s43')
from symcount import Ncon,typ
from math import factorial
p=int(sys.argv[1]);m=(p-1)//2
for k1 in range(m+1):
 for km in range(k1,m+1):
  for ki in range(m+1):
   kmi=2*m-k1-km-ki
   if ki<=kmi<=m:
    mus=tuple(typ(p,x) for x in [m,m,k1,km,ki,kmi])
    print(k1,km,ki,kmi,Ncon(p,mus)//factorial(p),flush=True)
