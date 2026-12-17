import sys
from conn import conn
def rep(l): return tuple(sorted(l,reverse=True))
for p in map(int,sys.argv[1:]):
    k=(p-3)//4; m=(p-1)//2
    rho=rep([4]*k+[2,1])
    c322=conn(rep([3]+[2]*(m-1)),rho,rho)
    c421=conn(rep([4]+[2]*(m-2)+[1]),rho,rho)
    sym=conn(rep([3]+[4]*k),rho,rep([2]*(2*k+1)+[1]))
    n=p-2
    if n%4==1:
        kk=(n-1)//4; A=conn(rep([2]*((n-1)//2)+[1]),rep([4]*kk+[1]),rep([4]*kk+[1]))
    else: A='n/a'
    print(p,'322:',c322,'sym322:',sym,'421:',c421,'A:',A,flush=True)
