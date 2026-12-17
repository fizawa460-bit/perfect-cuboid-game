import glob
from fractions import Fraction
from basis import B
from sub import indep, rref_solve
data={}
for f in ['a2_old.txt','c2.txt']:
    for line in open(f):
        p=line.split()
        if len(p)==3 and p[1]=='2': data[int(p[0])]=int(p[2])
data[77]=17760;data[81]=18928;data[85]=24948
ns=sorted(data);print(len(ns),ns[-1])
keys=indep(list(B))
fitn=ns[:len(keys)];val=ns[len(keys):]
inc,rk,A,piv=rref_solve([[B[k][n] for k in keys] for n in fitn],[data[n] for n in fitn])
print('rank',rk,'of',len(keys),'incons',inc)
sol={keys[c]:A[i][-1] for i,c in enumerate(piv)}
for n in val: print('validate',n,data[n],sum(v*B[k][n] for k,v in sol.items()))
for k,v in sol.items():
    if v: print(k,v)
