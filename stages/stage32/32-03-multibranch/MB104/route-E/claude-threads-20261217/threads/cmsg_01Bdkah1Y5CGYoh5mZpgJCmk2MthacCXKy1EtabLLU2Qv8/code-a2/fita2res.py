import sys
exec(open('fitres.py').read())
fn=sys.argv[2]
data={}
for line in open(fn):
    t=line.split()
    if len(t)>=2 and t[0].isdigit(): data[int(t[0])]=int(t[1])
for res in [1,3]:
  ds=[d for d in sorted(data) if d%4==res and d<X]
  for w2 in range(2,23,2):
    for pure in [True,False]:
      B=basisR(w2,res,pure)
      if not B: continue
      cols=[d for d in range(1,X) if d%4==res]
      R,piv=rref([[Fr(b[1][d]) for d in cols] for b in B]);dim=len(R)
      M=[[R[j][cols.index(d)] for j in range(dim)]+[Fr(data[d])] for d in ds]
      Rm,pv=rref(M);incons=any(p==dim for p in pv)
      if not incons: print("res",res,"w<=",w2/2,"pure",pure,"dim",dim,"pts",len(ds),"rank",len([p for p in pv if p<dim]),flush=True)
