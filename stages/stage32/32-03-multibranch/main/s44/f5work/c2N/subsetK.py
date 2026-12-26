# choose a subset of positive terms that still dominates at sample points (dropping positive terms is sound)
import sys, random, pickle
from fractions import Fraction as Fr
from exact2d import *
from pre2 import prep
fn=sys.argv[1]; NS=int(sys.argv[2]) if len(sys.argv)>2 else 150
out,reg=prep(fn,keep_S_eq=True); T=terms_from_prep(out); cons=reg_to_cons(reg); n=4
T=[(mu,rows if rows_good(rows) else normalize_rows(rows)) for mu,rows in T]
T=[(mu,r) for mu,r in T if r is not None]
random.seed(1)
def val(X,q): return sum(X[i]*q[i] for i in range(n))+X[n]
pts=[]
tries=0
while len(pts)<NS and tries<200000:
    tries+=1
    sc=random.choice([3,8,20,60])
    q=[random.randint(0,sc) for _ in range(n)]
    if all(val(c,q)>=0 for c in cons): pts.append(q)
def counts(q):
    box=[]
    for i in range(n):
        e=[Fr(0)]*(n+1); e[i]=Fr(1); e[n]=Fr(-q[i]); box.append(tuple(e)); e=[Fr(0)]*(n+1); e[i]=Fr(-1); e[n]=Fr(q[i]); box.append(tuple(e))
    node=Node(cons+box,n); res=[]
    for mu,rows in T:
        while True:
            try: P=count_poly(node,rows,n); break
            except NeedResidue as e: node.known[('mod',e.X,e.d)]=val(e.X,q)%e.d
        res.append(evalpoly(P,q))
    return res
M=[counts(q) for q in pts]
S=[i for i,(mu,r) in enumerate(T) if mu>0]; E=[i for i,(mu,r) in enumerate(T) if mu<0]
need=[-sum(T[i][0]*m[i] for i in E) for m in M]
# greedy: add S terms by largest total coverage of remaining deficit
keep=[]; cur=[0]*len(M)
while any(cur[k]<need[k]*Fr(2,1) for k in range(len(M))):
    best=None
    for i in S:
        if i in keep: continue
        gain=sum(min(T[i][0]*M[k][i], max(0,need[k]*Fr(2,1)-cur[k])) for k in range(len(M)))
        if best is None or gain>best[0]: best=(gain,i)
    if best is None or best[0]==0: break
    keep.append(best[1]); cur=[cur[k]+T[best[1]][0]*M[k][best[1]] for k in range(len(M))]
print('samples',len(M),'S',len(S),'kept',len(keep),'E',len(E),'uncovered',sum(1 for k in range(len(M)) if cur[k]<need[k]))
pickle.dump(sorted(keep),open(fn.replace('.pkl','.keep'),'wb'))
