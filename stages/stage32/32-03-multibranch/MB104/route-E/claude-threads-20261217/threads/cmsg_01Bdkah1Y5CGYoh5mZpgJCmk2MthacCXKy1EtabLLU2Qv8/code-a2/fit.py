import sys
from fractions import Fraction as Fr
X=200
def mul(a,b):
    c=[0]*X
    for i,x in enumerate(a):
        if x:
            for j in range(X-i):
                if b[j]: c[i+j]+=x*b[j]
    return c
A=[0]*X; Bt=[0]*X
for n in range(-20,21):
    if 4*n*n<X: A[4*n*n]+=1
    if (2*n+1)**2<X: Bt[(2*n+1)**2]+=1
def sig(n): return sum(d for d in range(1,n+1) if n%d==0)
E=[0]*X; E[0]=1
for n in range(1,X//4+1):
    if 4*n<X: E[4*n]=-24*sig(n)
one=[1]+[0]*(X-1)
def pw(s,k):
    r=one
    for _ in range(k): r=mul(r,s)
    return r
def basis(w2):  # w2 = 2*weight bound
    out=[]
    for i in range(0,w2//4+1):
        Ei=pw(E,i)
        for tot in range(0,w2-4*i+1):  # tot=a+b, weight tot/2
            for b in range(1,tot+1,2):
                a=tot-b
                out.append(((a,b,i),mul(mul(pw(A,a),pw(Bt,b)),Ei)))
    return out
def solve(rows,rhs):
    # least: exact solve if consistent, return solution or None, rank
    n=len(rows[0]); M=[[Fr(x) for x in r]+[Fr(y)] for r,y in zip(rows,rhs)]
    piv=[];r=0
    for c in range(n):
        p=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        inv=1/M[r][c]; M[r]=[x*inv for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                f=M[i][c]; M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        piv.append(c); r+=1
    incons=any(all(x==0 for x in row[:-1]) and row[-1]!=0 for row in M)
    return (not incons), r, n
data={}
for f in sys.argv[2:]:
    for line in open(f):
        t=line.split()
        if len(t)>=2: data[int(t[0])]=int(t[1])
w2=int(sys.argv[1])
B=basis(w2)
ds=sorted(data)
rows=[[b[1][d] for b in B] for d in ds]
ok,rk,n=solve(rows,[data[d] for d in ds])
print("w=",w2/2,"basis",n,"rank on data",rk,"points",len(ds),"consistent",ok)
