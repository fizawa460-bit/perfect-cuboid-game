# Lemma S3f (equivariant semicontinuity): for H with 4-point quotient (A1,A2,C_b,C_c) and an overgroup K (index 2,
# acting as the generic Klein involution of the 4 points), 
#   bad*(H) >= bad_gen(Q^H) - sum_pi bad_gen(Q^K_pi) - sum_{other minimal overgroups K'} bad(Fix K')
# bad_gen(Q^H) >= K''' value  p F(C_b)F(C_c)F(A1)F(A2)  (pairing (C_b,C_c | A1,A2), P'' ; needs b+c<=p-2)
# bad_gen(Q^K) = N_pc (two full points: p-cycle cusps only)
import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from place import placements
from symfix import ALLSUB, preserves, conj_class
from octa import group
from symclass import gname
from s2exact import Bq
from lemk_ref import npc, F
from fractions import Fraction
def isinv(p,x): return all(v<=2 for v in x)
def kval(p,d):
    if len(d)!=4: return None
    inv=[x for x in d if isinv(p,x)]; oth=[x for x in d if not isinv(p,x)]
    best=None
    import itertools
    for i,j in itertools.combinations(range(4),2):
        x,y=d[i],d[j]
        if not(isinv(p,x) and isinv(p,y)): continue
        b=(p-x.count(1))//2; c=(p-y.count(1))//2
        if b+c>p-2 or b==0 or c==0: continue
        rest=[d[k] for k in range(4) if k not in (i,j)]
        v=p*F(x)*F(y)*F(rest[0])*F(rest[1])
        if best is None or v>best: best=v
    return best
def check(p,T,S,AT):
    over=[K for K in ALLSUB if K<=AT and K>S]
    minimal=[K for K in over if not any(L<K for L in over)]
    DH=placements(p,T,S)
    L=0
    for d in DH:
        v=kval(p,d)
        if v is None: return None,('no K3 pairing',d)
        L+=v
    sub=0; info=[]
    for K in minimal:
        DK=placements(p,T,K)
        if all(len(d)==3 for d in DK):
            u=sum(Bq(p,d) for d in DK); info.append((gname(K),'B',int(u)))
        elif gname(K) in ('V4nn','D3') and all(len(d)==4 and npc(p,d)>0 for d in DK):
            u=sum(npc(p,d) for d in DK); info.append((gname(K),'gen',int(u)))
        else: return None,('overgroup',gname(K),DK)
        sub+=u
    return (L,sub),info
def isprime(n): return n>1 and all(n%q for q in range(2,int(n**.5)+1))
if __name__=='__main__':
    names=sys.argv[3].split(',') if len(sys.argv)>3 else ['C2v','C3']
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
                    over=[K for K in ALLSUB if K<=AT and K>S]
                    if not any(gname(K) in ('V4nn','D3') for K in over): continue   # only layers needing this
                    r,info=check(p,T,S,AT)
                    key=(gname(AT),gname(S))
                    if r is None: fails.append((T,key,info)); continue
                    L,sub=r; q=float(L/sub)
                    if key not in worst or q<worst[key][0]: worst[key]=(q,T,int(L),int(sub),info)
        for k,v in sorted(worst.items()): print(p,k,'min L/sub %.4g'%v[0],v[1:],flush=True)
        for f in fails[:5]: print(p,'cannot',f)
