import sys
from fit2 import mul,sig,X,one,pw,solve
from fractions import Fraction as Fr
def s3(n): return sum(d**3 for d in range(1,n+1) if n%d==0)
E2=[1]+[-24*sig(n) for n in range(1,X)]
E2q2=[0]*X
for n in range(0,X,2): E2q2[n]=E2[n//2]
a2=[2*x-y for x,y in zip(E2q2,E2)]
E4=[1]+[240*s3(n) for n in range(1,X)]
def basis(w):
    out=[]
    for i in range(0,w//2+1):
        for b in range(0,(w-2*i)//4+1):
            for a in range(0,(w-2*i-4*b)//2+1):
                out.append(((a,b,i),mul(mul(pw(a2,a),pw(E4,b)),pw(E2,i))))
    return out
data={}
for line in open(sys.argv[2]):
    t=line.split()
    if len(t)>=2: data[int(t[0])]=int(t[1])
w=int(sys.argv[1]); B=basis(w); ds=sorted(data)
rows=[[b[1][d] for b in B] for d in ds]
ok,rk,n,sol=solve(rows,[data[d] for d in ds])
print(sys.argv[2],"w<=",w,"basis",n,"rank",rk,"pts",len(ds),"consistent",ok)
