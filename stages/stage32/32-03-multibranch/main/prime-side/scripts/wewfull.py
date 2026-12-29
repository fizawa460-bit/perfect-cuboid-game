# Full run of Lemma K''' with the necklace count B(tau)=prod (r_j-1)!/|Aut L_j| on every layer not closed by K or K'.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import time
from symfix import layers, full_pair_npc, conj_class, ID
from kprime import kprime_npc
from tgen import types as _types
from symfix import preserves
from octa import group
SYMONLY=os.environ.get('SYMONLY')=='1'
def types(p):
    Ts=list(_types(p))
    if SYMONLY: Ts=[T for T in Ts if any(preserves(g,T) for g in group if g!=ID)]
    return Ts
from wewall import bound
from symfix import fix_group, ALLSUB
from hur import tk as _tk
def layers_fast(p,T):
    # like symfix.layers but never computes Fix(1) (the total 6-point Hurwitz number): for H=1 only bigger is needed,
    # and a positive lower bound for bad legs in Fix(1) exceeding bigger also shows Fix*(1) is nonempty.
    AT=[g for g in group if preserves(g,T)]
    subs=[S for S in ALLSUB if S<=frozenset(AT)]
    fix={}
    for S in subs:
        if S==frozenset([ID]): fix[S]=(None,[(tuple(_tk(p,k) for k in T),None)])
        else: fix[S]=fix_group(p,T,S,detail=True)
    exact={}
    for S in sorted(subs,key=len,reverse=True):
        if S==frozenset([ID]): continue
        exact[S]=fix[S][0]-sum(exact[K] for K in subs if K>S)
    bigger1=sum(exact[K] for K in subs if len(K)>1)
    return AT,subs,fix,exact,bigger1
import itertools
from swz import ind as _ind
def _norm(d): return tuple(sorted(d,reverse=True))
def additive_pairing(p,data):
    # Lemma K1': a tame degeneration whose outer pairs all have v-sum <= p-2 (EKS gives an additive product, never a p-cycle),
    # so the central 3-point piece is genus 0 without part p and N''' >= 1 (SWZ existence / necklace formula).
    d=[_norm(x) for x in data if _norm(x)!=(1,)*p]
    if any(p in x for x in d): return False
    v=[_ind(x) for x in d]; r=len(v)
    if r==3: return True
    if r==4:
        return any(v[a]+v[b]<=p-2 for a,b in itertools.combinations(range(4),2))
    if r==5:
        for c in range(5):
            o=[i for i in range(5) if i!=c]
            for a,b in itertools.combinations(o,2):
                e=[i for i in o if i not in (a,b)]
                if v[a]+v[b]<=p-2 and v[e[0]]+v[e[1]]<=p-2: return True
        return False
    if r==6:
        for perm in itertools.permutations(range(6)):
            if all(v[perm[2*i]]+v[perm[2*i+1]]<=p-2 for i in range(3)): return True
        return False
    return False
p=int(sys.argv[1]); shard=int(sys.argv[2]) if len(sys.argv)>2 else 0; nsh=int(sys.argv[3]) if len(sys.argv)>3 else 1
t0=time.time(); res={'ok':0,'no':0}
for ti,T in enumerate(types(p)):
    if ti%nsh!=shard: continue
    AT,subs,fix,exact,bigger1=layers_fast(p,T)
    done=set()
    for S in sorted(subs,key=len):
        isid=(S==frozenset([ID]))
        if not isid and exact[S]<=0: continue
        cc=conj_class(S,AT)
        if cc in done: continue
        done.add(cc)
        bigger=bigger1 if isid else fix[S][0]-exact[S]
        ex='?' if isid else exact[S]
        K=[full_pair_npc(p,list(d)) for d,h in fix[S][1]]+[kprime_npc(p,list(d)) for d,h in fix[S][1]]
        if any(x is not None and x>bigger for x in K): continue
        if bigger==0 and any(additive_pairing(p,list(d)) for d,h in fix[S][1]):
            res['ok']+=1; print(T,'|H|',len(S),'exact',ex,'bigger 0 additive-pairing OK',flush=True); continue
        b=0
        for d,h in fix[S][1]:
            b=max(b,bound(p,list(d),bigger))
            if b>bigger: break
        if isid and b<=bigger:
            tot1=fix_group(p,T,frozenset([ID]))
            if tot1-bigger<=0:
                print(T,'|H| 1 empty (all legs symmetric)',flush=True); continue
            ex=tot1-bigger
        ok=b>bigger; res['ok' if ok else 'no']+=1
        print(T,'|H|',len(S),'exact',ex,'bigger',bigger,'wew-bound',b,'OK' if ok else 'NO',flush=True)
print('p',p,'shard',shard,res,'time',round(time.time()-t0,1),flush=True)
