import sys,pickle,glob,numpy as np
sys.path.insert(0,sys.argv[1]); import build2 as b
K=b.full(5); print('kept',len(K))
from covers import invariant
inv=np.array([invariant(c[2]) for c in K])
# pairwise near duplicates with looser tolerances
for tol in [1e-7,1e-6,1e-5,1e-4,1e-3]:
    cnt=0
    o=np.argsort(inv[:,0].real); r=inv[o,0].real
    for a in range(len(o)):
        b2=a+1
        while b2<len(o) and r[b2]-r[a]<tol*(1+abs(r[a])):
            if np.abs(inv[o[b2]]-inv[o[a]]).max()<tol*(1+np.abs(inv[o[a]]).max()): cnt+=1
            b2+=1
    print(tol,cnt)
d=sys.argv[1]
import collections
tot=0
for fn in sorted(glob.glob(b.D+'/rigorous-upto5-20261118/inputs/data5/cov_5_*.pkl')):
    dd=pickle.load(open(fn,'rb')); print(fn[-14:], len(dd['covers']), collections.Counter(str(a) for x,a in dd['covers']))
