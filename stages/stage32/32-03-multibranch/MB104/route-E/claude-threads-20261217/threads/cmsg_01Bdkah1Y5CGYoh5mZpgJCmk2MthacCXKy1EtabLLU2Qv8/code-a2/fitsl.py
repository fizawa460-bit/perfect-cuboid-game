import sys
from fit2 import mul,sig,X,one,pw,solve
def s3(n): return sum(d**3 for d in range(1,n+1) if n%d==0)
def s5(n): return sum(d**5 for d in range(1,n+1) if n%d==0)
E2=[1]+[-24*sig(n) for n in range(1,X)]
E4=[1]+[240*s3(n) for n in range(1,X)]
E6=[1]+[-504*s5(n) for n in range(1,X)]
def basis(w):
    out=[]
    for i in range(0,w//2+1):
        for c in range(0,(w-2*i)//6+1):
            for b in range(0,(w-2*i-6*c)//4+1):
                out.append(((i,b,c),mul(mul(pw(E2,i),pw(E4,b)),pw(E6,c))))
    return out
data={}
for line in open(sys.argv[2]):
    t=line.split()
    if len(t)>=2: data[int(t[0])]=int(t[1])
w=int(sys.argv[1]); B=basis(w); ds=sorted(data)
rows=[[b[1][d] for b in B] for d in ds]
ok,rk,n,sol=solve(rows,[data[d] for d in ds])
print(sys.argv[2],"SL2 w<=",w,"basis",n,"rank",rk,"pts",len(ds),"consistent",ok)
