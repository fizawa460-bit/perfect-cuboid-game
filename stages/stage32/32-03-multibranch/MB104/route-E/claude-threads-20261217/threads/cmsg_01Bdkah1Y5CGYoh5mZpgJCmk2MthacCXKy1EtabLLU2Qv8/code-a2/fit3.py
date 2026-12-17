import sys
from fit2 import *
data={}
for line in open(sys.argv[2]):
    t=line.split()
    if len(t)>=2: data[int(t[0])]=int(t[1])
w=int(sys.argv[1]); dmin=int(sys.argv[3])
B=basis(w); ds=[d for d in sorted(data) if d>=dmin]
rows=[[b[1][d] for b in B] for d in ds]
ok,rk,n,sol=solve(rows,[data[d] for d in ds])
print("w<=",w,"dmin",dmin,"basis",n,"rank",rk,"pts",len(ds),"consistent",ok)
