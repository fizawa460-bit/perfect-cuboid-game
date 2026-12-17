import sys
exec(open('fitres.py').read())
data={}
for f in ['/home/user/w11/s44/sneg_a.txt','/home/user/w11/s44/sneg_b.txt','/home/user/w11/s44/sneg_c.txt']:
    for line in open(f):
        t=line.split()
        if len(t)==2 and t[0].isdigit(): data[int(t[0])]=int(t[1])
ds=sorted(data)
for w2 in [6,8,10,12]:
  for pure in [True,False]:
    B=basisR(w2,1,pure)
    cols=[d for d in range(1,X) if d%4==1]
    # independent basis by coefficient vectors
    R,piv=rref([[Fr(b[1][d]) for d in cols] for b in B])
    dim=len(R)
    # fit: rows=data points, unknowns = R rows
    M=[[R[j][cols.index(d)] for j in range(dim)]+[Fr(data[d])] for d in ds]
    Rm,pv=rref([r for r in M])
    incons=any(p==dim for p in pv)
    print("w<=",w2/2,"pure",pure,"dim",dim,"points",len(ds),"consistent",not incons,"rank",len([p for p in pv if p<dim]),flush=True)
