import sys
from fractions import Fraction
def sig(n,k=1): return sum(x**k for x in range(1,n+1) if n%x==0)
def run(files,c,pe,kernel_k):
    D={}
    for f in files:
        for l in open(f):
            x=l.split(); d=int(x[0]); D[d]=c*int(x[2])-pe*int(x[1])
    ds=sorted(D); d0=ds[0]
    G=[]
    for i,d in enumerate(ds):
        v=D[d]-sum(sig(d-2*j,kernel_k)*G[j] for j in range(i) if d-2*j>0 and (d-2*j-d0)>=0 and False)
        # kernel: D(d)=sum_j sig(d-d0+1-2j?) ...
    return D
