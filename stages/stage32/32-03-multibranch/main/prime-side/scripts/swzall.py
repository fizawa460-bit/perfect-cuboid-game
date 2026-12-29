import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# Conditional (SWZ) lower bound for every open layer (H=1 and H!=1) via tame degenerations of the quotient data.
import sys, itertools, time
from hur import Trans, tk
from swz import M, node_classes, ind, tripod_bound
from symfix import layers, full_pair_npc, conj_class, ID
from kprime import kprime_npc
from tgen import types
def norm(d): return tuple(sorted(d,reverse=True))
def bound(p,data,need=None):
    data=[norm(d) for d in data if norm(d)!=(1,)*p]
    r=len(data); best=0
    if r==3:
        # the fibre is all covers of this rigid 3-point type; SWZ gives >=1 bad one (no part p allowed)
        if any(p in d for d in data): return 0
        return 1 if Trans(tuple(data))>0 else 0
    if r==4:
        for (a,b),(c,d) in [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]:
            for (x,y),(z,w) in [((a,b),(c,d)),((c,d),(a,b))]:
                X,Y,Z,W=data[x],data[y],data[z],data[w]
                if ind(X)+ind(Y)==p-1: continue   # only then can the node be a p-cycle
                tot=0
                for lam in node_classes(Z,W):
                    if ind(X)+ind(Y)+ind(lam)!=2*p-2: continue
                    if Trans((X,Y,lam))==0: continue
                    tot+=M(Z,W,lam)
                best=max(best,tot)
        return best
    if r==5:
        for c in range(5):
            others=[i for i in range(5) if i!=c]
            for pa in itertools.combinations(others,2):
                pb=tuple(i for i in others if i not in pa)
                A=(data[pa[0]],data[pa[1]]); Bp=(data[pb[0]],data[pb[1]])
                if ind(A[0])+ind(A[1])==p-1 or ind(Bp[0])+ind(Bp[1])==p-1: continue
                tot=0
                for l1 in node_classes(*A):
                    for l2 in node_classes(*Bp):
                        if ind(l1)+ind(data[c])+ind(l2)!=2*p-2: continue
                        if Trans((l1,data[c],l2))==0: continue
                        tot+=M(*A,l1)*M(*Bp,l2)
                best=max(best,tot)
        return best
    if r==6:
        return tripod_bound(p,data,need)[0]
    return 0
if __name__=="__main__":
    p=int(sys.argv[1]); t0=time.time()
    shard=int(sys.argv[2]) if len(sys.argv)>2 else 0; nsh=int(sys.argv[3]) if len(sys.argv)>3 else 1
    skip=set()
    if len(sys.argv)>4:
        import ast
        for line in open(sys.argv[4]):
            if line.startswith('('): skip.add((ast.literal_eval(line.split(' |H|')[0]),int(line.split('|H| ')[1].split()[0]),int(line.split('exact ')[1].split()[0])))
    res={'ok':0,'no':0}
    for ti,T in enumerate(types(p)):
        if ti%nsh!=shard: continue
        AT,subs,fix,exact=layers(p,T)
        if fix[frozenset([ID])][0]==0: continue
        done=set()
        for S in sorted(subs,key=len):
            if exact[S]<=0: continue
            cc=conj_class(S,AT)
            if cc in done: continue
            done.add(cc)
            bigger=fix[S][0]-exact[S]
            if (T,len(S),exact[S]) in skip: continue
            K=[full_pair_npc(p,list(d)) for d,h in fix[S][1]]
            K2=[kprime_npc(p,list(d)) for d,h in fix[S][1]]
            if any(x is not None and x>bigger for x in K+K2): continue
            b=0
            for d,h in fix[S][1]:
                b=max(b,bound(p,list(d),bigger))
                if b>bigger: break
            ok=b>bigger
            res['ok' if ok else 'no']+=1
            print(T,'|H|',len(S),'exact',exact[S],'bigger',bigger,'swz-bound',b,'OK' if ok else 'NO',flush=True)
    print('p',p,res,'time',round(time.time()-t0,1))
