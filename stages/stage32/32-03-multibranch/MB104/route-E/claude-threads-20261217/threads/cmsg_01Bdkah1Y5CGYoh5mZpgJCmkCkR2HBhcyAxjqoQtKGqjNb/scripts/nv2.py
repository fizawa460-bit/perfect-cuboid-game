import sys
sys.path.insert(0,'/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk2MthacCXKy1EtabLLU2Qv8/s43')
from symcount import Ncon,ttyp
from math import factorial
def cnt(p,mus):
    mus=tuple(x for x in mus if any(e>1 for e in x))
    v=Ncon(p,tuple(sorted(mus)));assert v%factorial(p)==0;return v//factorial(p)
a=int(sys.argv[1])
for m in range(a+2,int(sys.argv[2])+1,2):
    n=2*m+1;q=tuple([4]*(m//2)+[1])
    print(a,m,cnt(n,(q,ttyp(n,a),ttyp(n,m-a))),flush=True)
