# min over K/K'-residual layers with bigger>0 of (full K''' necklace bound)/bigger
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import time
from symfix import layers, full_pair_npc, conj_class, ID
from kprime import kprime_npc
from tgen import types
from wewall import bound
p=int(sys.argv[1]); t0=time.time(); worst=[]
for T in types(p):
    AT,subs,fix,exact=layers(p,T)
    if fix[frozenset([ID])][0]==0: continue
    done=set()
    for S in sorted(subs,key=len):
        if exact[S]<=0: continue
        cc=conj_class(S,AT)
        if cc in done: continue
        done.add(cc)
        bigger=fix[S][0]-exact[S]
        if bigger==0: continue
        K=[full_pair_npc(p,list(d)) for d,h in fix[S][1]]+[kprime_npc(p,list(d)) for d,h in fix[S][1]]
        if any(x is not None and x>bigger for x in K): continue
        b=max(bound(p,list(d),None) for d,h in fix[S][1])
        worst.append((b/bigger,T,len(S),exact[S],bigger,b))
worst.sort()
print('p',p,'layers with bigger>0:',len(worst),'time',round(time.time()-t0,1))
for w in worst[:6]: print('  ratio %.2f'%w[0],w[1:])
