import sys
sys.path.insert(0,'/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk2MthacCXKy1EtabLLU2Qv8/s43')
from symcount import Ncon,ttyp
from math import factorial
def cnt(p,mus):
    mus=tuple(x for x in mus if any(e>1 for e in x))
    v=Ncon(p,tuple(sorted(mus)));assert v%factorial(p)==0;return v//factorial(p)
for n in map(int,sys.argv[1:]):
    m=(n-1)//2;q=tuple([4]*(m//2)+[1]);out=[]
    for a in range(0,m//2+1,2):
        out.append((a,m-a,cnt(n,(q,ttyp(n,a),ttyp(n,m-a)))))
    print(n,out,flush=True)
