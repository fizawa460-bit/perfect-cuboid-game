import sys
from fractions import Fraction as Fr
X=130
def mul(a,b):
    c=[0]*X
    for i,x in enumerate(a):
        if x:
            for j in range(X-i):
                if b[j]: c[i+j]+=x*b[j]
    return c
def sig(n): return sum(d for d in range(1,n+1) if n%d==0)
th=[0]*X
for n in range(-12,13):
    if n*n<X: th[n*n]+=1
T2=mul(th,th)
F=[sig(n) if n%2 else 0 for n in range(X)]
E=[1]+[-24*sig(n) for n in range(1,X)]
one=[1]+[0]*(X-1)
def pw(s,k):
    r=one
    for _ in range(k): r=mul(r,s)
    return r
def basis(w, extra=False):
    out=[]
    for i in range(0,w//2+1):
        for b in range(0,(w-2*i)//2+1):
            for a in range(0,w-2*i-2*b+1):
                v=mul(mul(pw(T2,a),pw(F,b)),pw(E,i))
                out.append(((a,b,i),v))
    if extra:  # D applied (redundant in QM but harmless)
        pass
    return out
def solve(rows,rhs):
    n=len(rows[0]); M=[[Fr(x) for x in r]+[Fr(y)] for r,y in zip(rows,rhs)]
    r=0;piv=[]
    for c in range(n):
        p=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]; inv=1/M[r][c]; M[r]=[x*inv for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                f=M[i][c]; M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        piv.append(c); r+=1
    incons=any(all(x==0 for x in row[:-1]) and row[-1]!=0 for row in M)
    sol={piv[k]:M[k][-1] for k in range(r)}
    return (not incons), r, n, sol
if __name__=='__main__':
    data={}
    for f in sys.argv[2:]:
        for line in open(f):
            t=line.split()
            if len(t)>=2: data[int(t[0])]=int(t[1])
    w=int(sys.argv[1]); B=basis(w); ds=sorted(data)
    rows=[[b[1][d] for b in B] for d in ds]
    ok,rk,n,sol=solve(rows,[data[d] for d in ds])
    print("w<=",w,"basis",n,"rank",rk,"pts",len(ds),"consistent",ok)
