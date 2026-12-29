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
p=int(sys.argv[1]); shard=int(sys.argv[2]) if len(sys.argv)>2 else 0; nsh=int(sys.argv[3]) if len(sys.argv)>3 else 1
t0=time.time(); res={'ok':0,'no':0}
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
        K=[full_pair_npc(p,list(d)) for d,h in fix[S][1]]+[kprime_npc(p,list(d)) for d,h in fix[S][1]]
        if any(x is not None and x>bigger for x in K): continue
        b=0
        for d,h in fix[S][1]:
            b=max(b,bound(p,list(d),bigger))
            if b>bigger: break
        ok=b>bigger; res['ok' if ok else 'no']+=1
        print(T,'|H|',len(S),'exact',exact[S],'bigger',bigger,'wew-bound',b,'OK' if ok else 'NO',flush=True)
print('p',p,'shard',shard,res,'time',round(time.time()-t0,1),flush=True)
