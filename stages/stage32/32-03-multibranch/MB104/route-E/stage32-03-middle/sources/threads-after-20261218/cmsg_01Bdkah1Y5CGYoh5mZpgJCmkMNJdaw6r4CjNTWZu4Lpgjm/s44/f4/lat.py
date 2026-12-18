import pickle,functools
from collections import Counter
def latcount(edges,caps,S,T):
    # caps: dict label->target sum for rest faces; returns Counter {(s,t):count} for s<=S,t<=T
    keys=['a','b']+sorted(caps)
    tgt={'a':S,'b':T}; tgt.update({k:v for k,v in caps.items()})
    res=Counter()
    E=list(edges)
    def rec(i,cur):
        if i==len(E):
            if all(cur[k]==caps[k] for k in caps): res[(cur['a'],cur['b'])]+=1
            return
        u,v=E[i]; y=1
        while True:
            c=dict(cur); c[u]+=y; c[v]+=y
            if any(c[k]>tgt[k] for k in keys): break
            rec(i+1,c); y+=1
    rec(0,{k:0 for k in keys})
    return res
def Cmodel(t,cs,S,T):
    cnt=pickle.load(open(f'skel{t}.pkl','rb'))
    caps={str(i):2*c for i,c in enumerate(cs)}
    tot=Counter()
    for st,m in cnt.items():
        r=latcount(st,caps,S,T)
        for k,v in r.items(): tot[k]+=m*v
    return tot
