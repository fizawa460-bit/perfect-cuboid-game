# Classify layers of symmetric types for all p (combinatorial only): which subgroup classes can have bigger-stabilizer legs,
# and whether the top layers close by Lemma K1' (additive pairing).
import sys, os, itertools, collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from place import placements
from symfix import ALLSUB, preserves, ID, conj_class
from octa import group
from tgen import types
from swz import ind
def addpair(p,d):
    if any(p in x for x in d): return False
    v=[ind(x) for x in d]; r=len(v)
    if r<=3: return r==3
    if r==4: return any(v[a]+v[b]<=p-2 for a,b in itertools.combinations(range(4),2))
    if r==5:
        for c in range(5):
            o=[i for i in range(5) if i!=c]
            for a,b in itertools.combinations(o,2):
                e=[i for i in o if i not in (a,b)]
                if v[a]+v[b]<=p-2 and v[e[0]]+v[e[1]]<=p-2: return True
        return False
    if r==6:
        return any(all(v[q[2*i]]+v[q[2*i+1]]<=p-2 for i in range(3)) for q in itertools.permutations(range(6)))
    return False
NAME={1:'1'}
def gname(S):
    n=len(S)
    from octa import order
    if n==2:
        g=[x for x in S if x!=ID][0]; fixed=sum(1 for i in range(6) if g[i]==i)
        return 'C2v' if fixed==2 else 'C2e'
    if n==4:
        from octa import order
        if any(order(x)==4 for x in S): return 'C4'
        fx=[sum(1 for i in range(6) if x[i]==i) for x in S if x!=ID]
        return 'V4n' if all(f==2 for f in fx) else 'V4nn'
    return {1:'1',3:'C3',6:'D3',8:'D4',12:'A4',24:'O'}[n]
if __name__=='__main__':
    ps=[int(x) for x in sys.argv[1:]]
    for p in ps:
        stat=collections.Counter(); fails=[]
        for T in types(p):
            AT=frozenset(g for g in group if preserves(g,T))
            if len(AT)==1: continue
            subs=[S for S in ALLSUB if S<=AT]
            D={S:placements(p,T,S) if len(S)>1 else None for S in subs}
            done=set()
            for S in sorted(subs,key=len):
                cc=conj_class(S,AT)
                if cc in done: continue
                done.add(cc)
                if len(S)==1:
                    big=any(D[K] for K in subs if len(K)>1)
                    key=(gname(AT),'1','big' if big else 'top')
                    stat[key]+=1
                    if not big: fails.append((T,'1','H=1 no bigger'))
                    continue
                if not D[S]: continue
                big=any(D[K] for K in subs if K>S)
                r=max(len(d) for d in D[S])
                if big:
                    stat[(gname(AT),gname(S),'big r%d'%r)]+=1
                else:
                    ok=any(addpair(p,d) for d in D[S])
                    stat[(gname(AT),gname(S),'top r%d'%r,'K1p' if ok else 'FAIL')]+=1
                    if not ok: fails.append((T,gname(S),D[S]))
        print('p',p)
        for k,v in sorted(stat.items()): print('  ',k,v)
        for f in fails[:10]: print('  FAIL',f)
        sys.stdout.flush()
