import sys
from fractions import Fraction as Fr
exec(open('predg.py').read().split("n=len(rows)")[0].replace("sys.argv[1]","'55'"))
# exact solve via Fractions, then try to minimize: solve with weights from high to low and report per-weight components
n=len(rows)
A=[[Fr(r[1][c]) for r in rows]+[Fr(G[c] if c>=4 else 0)] for c in cols]
rk=0;piv=[]
for c in range(n):
    p=next((i for i in range(rk,len(A)) if A[i][c]!=0),None)
    if p is None: continue
    A[rk],A[p]=A[p],A[rk];iv=1/A[rk][c];A[rk]=[x*iv for x in A[rk]]
    for i in range(len(A)):
        if i!=rk and A[i][c]!=0:
            f=A[i][c];A[i]=[x-f*y for x,y in zip(A[i],A[rk])]
    piv.append(c);rk+=1
sol=[Fr(0)]*n
for k,c in enumerate(piv): sol[c]=A[k][n]
Gs=[sum(sol[i]*rows[i][1][j] for i in range(n)) for j in range(X)]
print('G even coeffs', [str(Gs[j]) for j in range(0,40,2)])
# weight decomposition (not unique due to relations); compute each weight part's series
from collections import defaultdict
wt=lambda mo: sum(gens[g][0] for g in mo)
part=defaultdict(lambda:[Fr(0)]*X)
for i,(mo,s) in enumerate(rows):
    if sol[i]:
        w=wt(mo)
        for j in range(X): part[w][j]+=sol[i]*s[j]
for w in sorted(part): print('weight',w,[str(part[w][j]) for j in range(0,16)])
import pickle; pickle.dump([str(v) for v in Gs],open('Gs.pkl','wb'))
