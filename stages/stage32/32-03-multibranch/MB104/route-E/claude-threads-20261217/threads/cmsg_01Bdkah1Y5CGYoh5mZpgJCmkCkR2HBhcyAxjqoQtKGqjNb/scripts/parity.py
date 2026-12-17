import sys
S43='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk2MthacCXKy1EtabLLU2Qv8/s43'
sys.path.insert(0,S43);sys.path.insert(0,'/mnt/project-files/audit2-scripts')
import hurw_ind as H
from symcount import Ncon,typ,ttyp,s_count
from math import factorial
def cnt(p,mus):
    mus=tuple(x for x in mus if any(e>1 for e in x))
    v=Ncon(p,tuple(sorted(mus)));assert v%factorial(p)==0;return v//factorial(p)
for p in map(int,sys.argv[1:]):
    m=(p-1)//2;q=tuple([4]*(m//2)+[1])
    for a in range(m+1):
        r=m-a
        if a>r: continue
        N=H.Ncon(p,(m,m)+tuple(sorted((a,a,r,r))))//factorial(p)
        sr=s_count(p,a,a,r); sa=s_count(p,r,r,a)
        sn=cnt(p,(q,q,typ(p,a),typ(p,r)))
        nV=cnt(p,(q,ttyp(p,a),ttyp(p,r))) if a%2==0 and r%2==0 else 0
        print(p,(a,a,r,r),"N",N,"s_r",sr,"s_a",sa,"s_neg",sn,"n_V",nV,
              "par_ok",len({N%2,sr%2,sa%2,sn%2,nV%2})==1,"mod4_ok",(sr+sa+sn-N-2*nV)%4==0,flush=True)
