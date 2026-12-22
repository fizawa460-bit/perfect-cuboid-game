import pickle,sys
from fractions import Fraction as Fr
from collections import defaultdict
cls,var,val=pickle.load(open(sys.argv[1],'rb'))
marg=float(sys.argv[2]) if len(sys.argv)>2 else 1.03
G2={}
for ci,c in enumerate(cls): G2[1000+ci]={g:Fr(1) for g in c}
use=defaultdict(dict)
for i,(ci,h) in enumerate(var):
    v=val.get(i,0)
    if v>1e-9: use[h][1000+ci]=Fr(min(1.0,v*marg)).limit_denominator(200)
for h,d in use.items():
    s=sum(d.values())
    if s>1:
        for g in d: d[g]=d[g]/s
    import math
    for g,v in d.items():
        v=Fr(math.floor(v*840),840)
        if v>0: G2[g][h]=G2[g].get(h,0)+v
pickle.dump((G2,{}),open(sys.argv[3],'wb'))
print(len(G2), sum(len(v) for v in G2.values()))
