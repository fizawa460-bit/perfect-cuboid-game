from fractions import Fraction as Fr
import sys
a={int(l.split()[0]):int(l.split()[1]) for l in open('/home/user/w11/a2/alt2f.txt')}
for f in ['/home/user/w11/a2/alt2g.txt']:
    try:
        for l in open(f):
            p=l.split()
            if len(p)>=2: a[int(p[0])]=int(p[1])
    except: pass
X=max(a)+1
def sig(n,k=1): return sum(d**k for d in range(1,n+1) if n%d==0)
def mul(A,B):
    C=[0]*X
    for i,x in enumerate(A):
        if x:
            for j in range(X-i): C[i+j]+=x*B[j]
    return C
th=[0]*X
for n in range(-20,21):
    if n*n<X: th[n*n]+=1
t2=mul(th,th)
F=[0]*X
for n in range(1,X,2): F[n]=sig(n)
def E2(s):
    e=[0]*X; e[0]=1
    for n in range(1,X):
        if n%s==0: e[n]=-24*sig(n//s)
    return e
gens={'t':(1,t2),'F':(2,F),'E':(2,E2(1)),'E2':(2,E2(2)),'E4':(2,E2(4))}
names=sys.argv[2].split(',')
Wmin,Wmax=map(int,sys.argv[1].split('-'))
def mons(w,start=0):
    if w==0: yield (); return
    for i in range(start,len(names)):
        k=gens[names[i]][0]
        if k<=w:
            for rest in mons(w-k,i): yield (names[i],)+rest
rows=[]
for w in range(Wmin,Wmax+1):
    for mo in mons(w):
        s=[1]+[0]*(X-1)
        for g in mo: s=mul(s,gens[g][1])
        rows.append((mo,s))
odd=[d for d in range(1,X,2)]
P=(1<<61)-1
def rank_and_check(rows,cols,target):
    A=[[r[1][c]%P for r in rows]+[target[c]%P] for c in cols]
    n=len(rows);rk=0;piv=[]
    for c in range(n):
        p=next((i for i in range(rk,len(A)) if A[i][c]),None)
        if p is None: continue
        A[rk],A[p]=A[p],A[rk];iv=pow(A[rk][c],P-2,P);A[rk]=[x*iv%P for x in A[rk]]
        for i in range(len(A)):
            if i!=rk and A[i][c]:
                f=A[i][c];A[i]=[(x-f*y)%P for x,y in zip(A[i],A[rk])]
        piv.append(c);rk+=1
    inc=sum(1 for i in range(rk,len(A)) if A[i][n])
    return rk,inc
T=[0]*X
for d,v in a.items(): T[d]=v
rk,inc=rank_and_check(rows,odd,T)
print(sys.argv[1:],'rows',len(rows),'rank on odd',rk,'points',len(odd),'inconsistent',inc)
