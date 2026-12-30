# Lemma S3e check: bad*(H) >= sum_pi N_pc(Q^H_pi) - sum_{K minimal overgroups} U(K),
# U(K) = sum over placements: N_pc (4-point, two full pts; = sum of deltabar over Fix(K) by Z20'')
#        or B (3-point; >= sum deltabar since deltabar<=1 and >0 only on bad legs)
import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from place import placements
from symfix import ALLSUB, preserves, conj_class
from octa import group
from symclass import gname
from s2exact import Bq
from lemk_ref import npc
from fractions import Fraction
def U(p,T,K):
    D=placements(p,T,K); s=0; kinds=set()
    for d in D:
        if len(d)==3: s+=Bq(p,d); kinds.add('3')
        else:
            v=npc(p,d)
            if v==0: return None,'4pt-no2full:%d'%len(d)
            s+=v; kinds.add('4f')
    return s,''.join(sorted(kinds))
def check(p,T,S,AT):
    subs=[K for K in ALLSUB if K<=AT]
    over=[K for K in subs if K>S]
    minimal=[K for K in over if not any(L<K for L in over)]
    rhs=0; info=[]
    for K in minimal:
        u,k=U(p,T,K)
        if u is None: return None,(gname(K),k)
        rhs+=u; info.append((gname(K),k,u))
    N=sum(npc(p,d) for d in placements(p,T,S))
    return (N,rhs),info
def isprime(n): return n>1 and all(n%q for q in range(2,int(n**.5)+1))
if __name__=='__main__':
    names=sys.argv[3].split(',') if len(sys.argv)>3 else ['C2v','C2e','C3']
    for p in range(int(sys.argv[1]),int(sys.argv[2])+1):
        if not isprime(p) or p<11: continue
        m=(p-1)//2; Ts=[]
        if p%3==1: Ts.append(((p-1)//3,)*6)
        for c in range(1,m):
            a=p-1-2*c
            if 0<=a<=m and a!=c: Ts.append((a,a,c,c,c,c))
        worst={}; fails=[]
        for T in Ts:
            AT=frozenset(g for g in group if preserves(g,T)); done=set()
            for S in ALLSUB:
                if S<=AT and gname(S) in names:
                    cc=conj_class(S,AT)
                    if cc in done: continue
                    done.add(cc)
                    if not placements(p,T,S): continue
                    r,info=check(p,T,S,AT)
                    key=(gname(AT),gname(S))
                    if r is None: fails.append((T,key,info)); continue
                    N,rhs=r
                    q=float(N/rhs) if rhs else float('inf')
                    if key not in worst or q<worst[key][0]: worst[key]=(q,T,int(N),int(rhs),info)
        for k,v in sorted(worst.items()): print(p,k,'min LHS/RHS %.3g'%v[0],v[1],v[2],v[3])
        for f in fails[:6]: print(p,'cannot',f)
        sys.stdout.flush()
