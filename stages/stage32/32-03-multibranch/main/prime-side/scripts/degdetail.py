import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import ast
from fractions import Fraction
from math import gcd
from hur import H, Trans
from swz import M, node_classes, ind
import wew
def norm(d): return tuple(sorted(d,reverse=True))
p=int(sys.argv[1]); data=[norm(x) for x in ast.literal_eval(sys.argv[2])]
for (a,b_),(c,d) in [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]:
    if ind(data[a])+ind(data[b_])==p-1: print('skip',(a,b_)); continue
    tot=0
    for (x,y),(z,w) in [((a,b_),(c,d)),((c,d),(a,b_))]:
        X,Y,Z,W=data[x],data[y],data[z],data[w]
        for lam in node_classes(Z,W):
            if ind(X)+ind(Y)+ind(lam)!=2*p-2: continue
            if Trans((X,Y,lam))==0: continue
            b=wew.B_exact(p,(X,Y,lam)); m=M(Z,W,lam); tot+=m*b
            print('  pairing',(a,b_),'central',(X,Y,lam),'H',H((X,Y,lam)),'B',b,'t',[str(wew.t_exact(p,L)) for L in (X,Y,lam)],'M_outer',m)
    print('pairing',((a,b_),(c,d)),'total',tot)
