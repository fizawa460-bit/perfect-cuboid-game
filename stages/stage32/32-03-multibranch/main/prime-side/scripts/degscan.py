import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import itertools, random
from fractions import Fraction
from wew2 import central, outer, norm
from swz import node_classes, ind
from hur import H, allparts
def pairing_vals(p,data):
    res={}
    for (a,b_),(c,d) in [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]:
        if ind(data[a])+ind(data[b_])==p-1: continue
        tot=Fraction(0)
        for (x,y),(z,w) in [((a,b_),(c,d)),((c,d),(a,b_))]:
            X,Y,Z,W=data[x],data[y],data[z],data[w]
            for lam in node_classes(Z,W):
                if ind(X)+ind(Y)+ind(lam)!=2*p-2: continue
                n,bb=central(p,(X,Y,lam))
                if n==0: continue
                mo,bo=outer(p,Z,W,lam)
                tot+=mo*bb
        res[((a,b_),(c,d))]=tot
    return res
p=int(sys.argv[1]); random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1)
P=[L for L in allparts(p) if p not in L and L!=(1,)*p]
cnt=0; incons=0
for trial in range(4000):
    data=[random.choice(P) for _ in range(4)]
    if sum(ind(x) for x in data)!=2*p-2: continue
    data=[norm(x) for x in data]
    n=H(tuple(data))
    if n==0: continue
    v=pairing_vals(p,data)
    if len(v)<2: continue
    cnt+=1
    vals=set(v.values())
    if len(vals)>1:
        incons+=1
        if incons<=8: print('INCONS',data,'n',n,{k:float(x) for k,x in v.items()})
    elif cnt<=5: print('ok',data,'n',n,{k:float(x) for k,x in v.items()})
    if cnt>=int(os.environ.get("NS","60")): break
print('checked',cnt,'inconsistent',incons)
