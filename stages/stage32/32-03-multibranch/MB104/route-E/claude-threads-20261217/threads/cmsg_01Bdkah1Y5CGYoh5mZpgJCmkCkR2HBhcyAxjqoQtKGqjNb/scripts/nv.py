import sys
sys.path.insert(0,'/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk2MthacCXKy1EtabLLU2Qv8/s43')
from symcount import Ncon,ttyp
from math import factorial
def cnt(p,mus):
    mus=tuple(x for x in mus if any(e>1 for e in x))
    v=Ncon(p,tuple(sorted(mus)));assert v%factorial(p)==0;return v//factorial(p)
for p in map(int,sys.argv[1:]):
    m=(p-1)//2;q=tuple([4]*(m//2)+[1])
    print(p,[((a,m-a),cnt(p,(q,ttyp(p,a),ttyp(p,m-a)))) for a in range(0,m//2+1,2) if (m-a)%2==0],flush=True)
