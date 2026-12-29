import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# placement-resolved subtraction for layers left by K, K', K'''
import sys, time
from symfix2 import fix_group, ALLSUB, preserves, conj_class, ID, group, SPECIAL, mob, eq
from symfix import full_pair_npc
from kprime import kprime_npc
from swzall import bound
from tgen import types
def special_set(G):
    out=set()
    for k,z in enumerate(SPECIAL):
        for g in G:
            if g==ID: continue
            M=group[g]
            if eq(mob(M,z),z): out.add(k); break
    return frozenset(out)
def analyse(p,T,use_swz=True):
    AT=[g for g in group if preserves(g,T)]
    subs=[S for S in ALLSUB if S<=frozenset(AT)]
    F={S:fix_group(p,T,S,detail=True,sig=True)[1] for S in subs}
    SP={S:special_set(S) for S in subs}
    # per placement exact counts
    exactP={}
    for S in sorted(subs,key=len,reverse=True):
        d={}
        for data,h,sg in F[S]:
            sub=0
            for K in subs:
                if K>S:
                    for sgK,e in exactP[K].items():
                        if frozenset(x for x in sgK if x[0] in SP[S])==sg: sub+=e
            d[sg]=h-sub
        exactP[S]=d
    out=[]
    done=set()
    for S in sorted(subs,key=len):
        tot=sum(exactP[S].values())
        if tot<=0: continue
        cc=conj_class(S,AT)
        if cc in done: continue
        done.add(cc)
        best=None
        for data,h,sg in F[S]:
            bigger=h-exactP[S][sg]
            cands=[full_pair_npc(p,list(data)),kprime_npc(p,list(data))]
            if use_swz: cands.append(bound(p,list(data)))
            v=max([c for c in cands if c is not None]+[0])
            ok=v>bigger
            if best is None or (ok and not best[0]): best=(ok,data,h,exactP[S][sg],v,bigger)
        out.append((len(S),tot,best))
    return out
if __name__=="__main__":
    p=int(sys.argv[1]); targets=[eval(x) for x in sys.argv[2:]]
    for T in targets:
        for r in analyse(p,T): print(p,T,'|H|',r[0],'exact',r[1],'OK' if r[2][0] else 'NO',r[2][2:])
