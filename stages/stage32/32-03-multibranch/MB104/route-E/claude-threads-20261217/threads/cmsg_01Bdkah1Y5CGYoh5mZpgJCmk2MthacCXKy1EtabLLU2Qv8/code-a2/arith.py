import pickle,sys,itertools
from fractions import Fraction as Fr
Gs=[Fr(v) for v in pickle.load(open('Gs.pkl','rb'))]
NMAX=len(Gs)//2
Gq=[Gs[2*n] for n in range(NMAX)]
def chi(d): return 0 if d%2==0 else (1 if d%4==1 else -1)
def divs(n): return [e for e in range(1,n+1) if n%e==0]
def sig(n,k): return sum(e**k for e in divs(n)) if n>=1 and n==int(n) else 0
def ea(n,k): return sum(chi(n//e)*e**k for e in divs(n)) if n>=1 else 0
def eb(n,k): return sum(chi(e)*e**k for e in divs(n)) if n>=1 else 0
pool={}
for k in (1,3,5):
    for i in range(0,3):
        w=k+1+2*i
        for s in (1,2,4):
            pool[('sig',k,i,s)]=(w,lambda n,k=k,i=i,s=s: n**i*sig(n//s,k) if n%s==0 else 0)
for k in (0,2,4):
    for i in range(0,3):
        w=k+1+2*i
        for s in (1,2,4):
            pool[('ea',k,i,s)]=(w,lambda n,k=k,i=i,s=s: n**i*ea(n//s,k) if n%s==0 else 0)
            pool[('eb',k,i,s)]=(w,lambda n,k=k,i=i,s=s: n**i*eb(n//s,k) if n%s==0 else 0)
ws=set(map(int,sys.argv[1].split(',')))
keys=[k for k,(w,f) in pool.items() if w in ws]
ns=list(range(1,NMAX))
rows=[[Fr(pool[k][1](n)) for k in keys] for n in ns]
# solve least: gaussian on augmented
A=[r+[Gq[n]] for r,n in zip(rows,ns)]
m=len(keys);rk=0;piv=[]
for c in range(m):
    p=next((i for i in range(rk,len(A)) if A[i][c]!=0),None)
    if p is None: continue
    A[rk],A[p]=A[p],A[rk];iv=1/A[rk][c];A[rk]=[x*iv for x in A[rk]]
    for i in range(len(A)):
        if i!=rk and A[i][c]!=0:
            f=A[i][c];A[i]=[x-f*y for x,y in zip(A[i],A[rk])]
    piv.append(c);rk+=1
inc=sum(1 for i in range(rk,len(A)) if A[i][m]!=0)
print('weights',ws,'unknowns',m,'rank',rk,'points',len(ns),'incons',inc)
if inc==0:
    for k_,c in enumerate(piv):
        if A[k_][m]!=0: print(keys[c],A[k_][m])
