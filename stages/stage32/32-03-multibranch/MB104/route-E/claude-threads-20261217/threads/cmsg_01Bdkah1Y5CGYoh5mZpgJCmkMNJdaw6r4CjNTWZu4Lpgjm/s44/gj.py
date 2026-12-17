import sys
sys.path.insert(0,'/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk2MthacCXKy1EtabLLU2Qv8/s43')
sys.setrecursionlimit(10000)
from symcount import Ncon,typ
from math import factorial as f
def cnt(p,mus):
    mus=tuple(sorted(x for x in mus if any(e>1 for e in x)))
    v=Ncon(p,mus);assert v%f(p)==0;return v//f(p)
for p in map(int,sys.argv[1:]):
    m=(p-1)//2
    for a in range(1,m):
        r=m-a
        F=p*p*(f(m+a)//(f(r)*f(2*a+1)))*(f(m+r)//(f(a)*f(2*r+1)))
        H=cnt(p,((p,),typ(p,m),typ(p,r),typ(p,a)))
        print(p,a,"p*H(c,o,Tr,Ta)",p*H,"F_GJ",F,p*H==F)
