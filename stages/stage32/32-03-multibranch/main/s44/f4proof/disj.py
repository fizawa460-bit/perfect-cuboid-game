# rebuild START events as disjoint (priority order over positive edges); END unchanged
import itertools, pickle
from symb import G, solve, rhs
from fractions import Fraction as Fr
def evs(E,pi,fix1,ge2):
    # fix1: edges set to 1 ; ge2: edges required >=2 (extra condition y>=2)
    U=[i for i in range(len(E)) if i not in fix1]
    M=[[0]*len(U) for _ in range(4)]; Rr=rhs(pi)
    for j,i in enumerate(U):
        u,w=E[i]; M[u][j]+=1; M[w][j]+=1
    for i in fix1:
        u,w=E[i]; Rr[u][4]-=1; Rr[w][4]-=1
    piv,free,rows,cons=solve(M,Rr)
    ys=[(U[piv[k]],rows[k][1],[rows[k][0][f] for f in free]) for k in range(len(piv))]
    return [U[f] for f in free],cons,ys
out=[]
names='ab01'
for gi,(m,E,v) in enumerate(G):
    lab=' '.join(names[u]+names[w] for u,w in E)
    neg=[i for i,x in enumerate(v) if x<0]; pos=[i for i,x in enumerate(v) if x>0]
    for pi in ((0,1),(1,0)):
        for i in neg:
            free,cons,ys=evs(E,pi,(i,),())
            out.append(dict(g=gi,lab=lab,pi=pi,kind='END',w=m,free=free,cons=cons,ys=ys,ge2=[]))
        for k,e in enumerate(pos):
            free,cons,ys=evs(E,pi,(e,),())
            out.append(dict(g=gi,lab=lab,pi=pi,kind='START',w=m,free=free,cons=cons,ys=ys,ge2=pos[:k]))
pickle.dump(out,open('disj.pkl','wb'))
print(len(out))
