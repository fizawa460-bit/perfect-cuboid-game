import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sys, time
from symfix import layers, full_pair_npc, conj_class, ID
from tgen import types
from collections import Counter
from kprime import kprime_npc
p=int(sys.argv[1]); verbose=len(sys.argv)>2
t0=time.time()
stat=Counter(); openlist=[]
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
        best=None
        for data,h in fix[S][1]:
            n=full_pair_npc(p,list(data))
            if n is not None and (best is None or n>best): best=n
        best2=None
        for data,h in fix[S][1]:
            n=kprime_npc(p,list(data))
            if n is not None and (best2 is None or n>best2): best2=n
        if best is not None and best>bigger: kind='closed'
        elif best2 is not None and best2>bigger: kind='closedK2'
        elif best is None and best2 is None: kind='open-nofull'
        else: kind='open-ineq'
        stat[(len(S)==1, kind)]+=1
        if kind!='closed': openlist.append((T,len(S),exact[S],kind,best,best2,bigger))
        if verbose: print(T,'|H|',len(S),'exact',exact[S],'Npc',best,'NpcK2',best2,'bigger',bigger,kind)
print('p',p,dict(stat),'time',round(time.time()-t0,1))
for o in openlist[:400]:
    if o[3]=='open-ineq' or verbose: print('  ',o)
