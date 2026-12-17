import sys
sys.path.insert(0,'/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk2MthacCXKy1EtabLLU2Qv8/s43')
sys.setrecursionlimit(10000)
from symcount import Ncon,typ,s_count
from math import factorial,comb
def cnt(p,mus):
    mus=tuple(sorted(x for x in mus if any(e>1 for e in x)))
    v=Ncon(p,mus);assert v%factorial(p)==0;return v//factorial(p)
for p in map(int,sys.argv[1:]):
    m=(p-1)//2;o=typ(p,m)
    for a in range(1,m):
        r=m-a
        if a>r: continue
        N=cnt(p,(o,o,typ(p,a),typ(p,a),typ(p,r),typ(p,r)))
        sadj=cnt(p,(o,o,o,typ(p,r),typ(p,a)))
        sr=s_count(p,a,a,r); sa=s_count(p,r,r,a)
        print(p,a,r,"N",N,"sadj",sadj,"C*sadj",comb(m,a)*sadj,"N/(C*sadj)",round(N/(comb(m,a)*sadj),2),"s_r",sr,"s_a",sa,flush=True)
