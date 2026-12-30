# consistency: the two-sided count n - g_gen must be the same for every tame degeneration of a 4-point datum
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction
from wew2 import central, outer, norm
from swz import node_classes, ind
from hur import H
def all4(p,data):
    data=[norm(d) for d in data]
    out=[]
    for (a,b_),(c,d) in [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]:
        for (x,y),(z,w) in [((a,b_),(c,d)),((c,d),(a,b_))]:
            X,Y,Z,W=data[x],data[y],data[z],data[w]
            if ind(X)+ind(Y)==p-1 or ind(Z)+ind(W)==p-1: continue
            tot=Fraction(0); ntot=Fraction(0)
            for lam in node_classes(Z,W):
                if ind(X)+ind(Y)+ind(lam)!=2*p-2: continue
                n,bb=central(p,(X,Y,lam))
                if n==0: continue
                mo,bo=outer(p,Z,W,lam)
                tot+=mo*n-(mo-bo)*(n-bb); ntot+=mo*n
            out.append(((x,y),(z,w),float(ntot),float(tot)))
    return out
if __name__=="__main__":
    import ast
    p=int(sys.argv[1]); data=ast.literal_eval(sys.argv[2])
    print('H',H(tuple(norm(d) for d in data)))
    for o in all4(p,data): print(o)
