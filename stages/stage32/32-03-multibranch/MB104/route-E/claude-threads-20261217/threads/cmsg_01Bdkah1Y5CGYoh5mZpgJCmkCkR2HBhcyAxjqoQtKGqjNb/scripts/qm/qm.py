import sys
from fractions import Fraction as Fr
N=130
def mul(a,b):
    c=[0]*N
    for i,x in enumerate(a):
        if x:
            for j in range(N-i): c[i+j]+=x*b[j]
    return c
th=[0]*N
for k in range(-12,13):
    if k*k<N: th[k*k]+=1
def sig(n,k,odd=False):
    return sum(d**k for d in range(1,n+1) if n%d==0 and (not odd or d%2))
F=[0]+[sig(n,1,True) if n%2 else sig(n,1,True) for n in range(1,N)]  # sum of odd divisors
# Gamma0(4) weight 2 form: sum_{n odd} sigma1(n) q^n
F=[0]*N
for n in range(1,N,2): F[n]=sig(n,1)
E2=[1]+[-24*sig(n,1) for n in range(1,N)]
one=[1]+[0]*(N-1)
def pw(a,k):
    r=one
    for _ in range(k): r=mul(r,a)
    return r
th2=mul(th,th)
basis={}
W=int(sys.argv[1]) if len(sys.argv)>1 else 5
for j in range(0,2*W+1):
  for b in range(0,W+1):
    for c in range(0,W+1):
      w=j+2*b+2*c
      if 1<=w<=W:
        basis[(j,b,c)]=mul(mul(pw(th2,j),pw(F,b)),pw(E2,c))
data={}
for line in open('/home/user/yneg/fast/a2all.txt'):
    n,a,v=map(int,line.split()); data[n]=v
data[1]=0
ns=sorted(data)
keys=sorted(basis)
rows=[[Fr(basis[k][n]) for k in keys]+[Fr(data[n])] for n in ns]
# gaussian elimination
def rref(M):
    M=[r[:] for r in M];piv=[];r=0
    nc=len(M[0])-1
    for c in range(nc):
        p=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        inv=1/M[r][c];M[r]=[x*inv for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                f=M[i][c];M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        piv.append(c);r+=1
    return M,piv,r
M,piv,r=rref(rows)
incons=[i for i in range(r,len(M)) if M[i][-1]!=0]
print('basis',len(keys),'points',len(ns),'rank',r,'inconsistent rows',len(incons))
# solution: set free vars 0
sol=[Fr(0)]*len(keys)
for i,c in enumerate(piv): sol[c]=M[i][-1]
pred=[sum(s*basis[k][n] for s,k in zip(sol,keys)) for n in range(N)]
print('pred85',pred[85],'pred117',pred[117],'pred121',pred[121])
print([ (n,pred[n]) for n in range(1,N) if pred[n]!=0 and n%4!=1][:5])
