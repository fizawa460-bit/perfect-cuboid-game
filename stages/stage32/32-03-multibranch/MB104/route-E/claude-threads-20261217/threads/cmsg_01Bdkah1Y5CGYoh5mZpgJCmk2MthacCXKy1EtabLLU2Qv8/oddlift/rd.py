# usage: rd.py p K file1 file2 ... ; prints per-class per-label counts
import sys,itertools
from cls import orb
p=int(sys.argv[1]);K=int(sys.argv[2]);fs=sys.argv[3:];m=(p-1)//2
res=[]
for f in fs:
    o=open(f).read().split(); res.append(dict(zip(o[::2],map(int,o[1::2]))))
labs=[str(K)+''.join(map(str,a)) for a in itertools.product(range(m+1),repeat=3) if sum(a)==2*m-K]
cl={}
for lab in labs: cl.setdefault(min(orb(lab)),[]).append(lab)
for rep,L in sorted(cl.items()):
    print(rep,' '.join(f"{lab}:"+'/'.join(str(r.get(lab,0)) for r in res) for lab in L))
