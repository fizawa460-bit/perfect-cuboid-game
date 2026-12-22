import pickle, glob
from collections import defaultdict
rows=pickle.load(open('perG.pkl','rb'))
for f in sorted(glob.glob('dense_26_9_*.pkl')): rows+=pickle.load(open(f,'rb'))
bad=sorted(set(g for x,d in rows for g,v in d.items() if v<0)); bs=set(bad)
par={g:g for g in bad}
def find(a):
    while par[a]!=a: par[a]=par[par[a]]; a=par[a]
    return a
nunc=0
for x,d in rows:
    negs=[g for g,v in d.items() if v<0]
    if not negs: continue
    goodpos=sum(v for g,v in d.items() if v>0 and g not in bs)
    tot=sum(v for g,v in d.items() if v<0)
    if goodpos < -tot:   # good partners alone insufficient here -> merge bads at this point
        nunc+=1
        mem=[g for g,v in d.items() if g in bs]
        for g in mem[1:]: par[find(g)]=find(mem[0])
cl=defaultdict(list)
for g in bad: cl[find(g)].append(g)
print("points needing bad partners",nunc,"clusters",len(cl),sorted(len(v) for v in cl.values()))
pickle.dump(list(cl.values()),open('clusters.pkl','wb'))
