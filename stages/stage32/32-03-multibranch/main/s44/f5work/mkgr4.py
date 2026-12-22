import pickle,sys,math
from fractions import Fraction as Fr
from collections import defaultdict
cls,var,val=pickle.load(open(sys.argv[1],'rb'))
FIX=pickle.load(open(sys.argv[2],'rb')); marg=float(sys.argv[3])
G2={}
for ci,c in enumerate(cls): G2[1000+ci]={g:Fr(1) for g in c}
fixsum=defaultdict(Fr)
for ci,m in FIX.items():
    for h,v in m.items(): G2[1000+ci][h]=v; fixsum[h]+=v
use=defaultdict(dict)
for i,(ci,h) in enumerate(var):
    if ci in FIX: continue
    v=val.get(i,0)
    if v>1e-9: use[h][1000+ci]=v*marg
for h,d in use.items():
    cap=float(1-fixsum[h]); s=sum(d.values())
    sc=min(1.0,cap/s) if s>0 else 1
    for g,v in d.items():
        q=Fr(math.floor(v*sc*840),840)
        if q>0: G2[g][h]=G2[g].get(h,0)+q
tot=defaultdict(Fr)
for g,m in G2.items():
    for h,v in m.items():
        if not any(h in c for c in cls): tot[h]+=v
assert all(v<=1 for v in tot.values()), max(tot.values())
pickle.dump((G2,{}),open(sys.argv[4],'wb')); print('ok',len(G2))
