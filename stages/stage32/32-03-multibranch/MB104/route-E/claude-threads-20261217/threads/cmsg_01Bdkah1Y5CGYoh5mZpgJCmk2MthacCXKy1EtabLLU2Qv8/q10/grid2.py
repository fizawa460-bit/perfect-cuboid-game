import sys,itertools; sys.path.insert(0,'/home/user/q10')
from t2 import *
Z=loadfull('0211'); n=len(Z)
base=[[z[i] for z in Z] for i in range(4)]
for e in [(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1),(1,1,0,0),(1,0,1,0),(1,0,0,1),(0,1,1,0),(0,1,0,1),(0,0,1,1),(1,-1,0,0),(1,0,-1,0),(1,0,0,-1),(0,1,-1,0),(0,1,0,-1),(0,0,1,-1)]:
    vals=[]
    for k in range(n):
        v=(Dm(1),Dm(0))
        for j in range(4):
            if e[j]: v=mul(v,pw(base[j][k],e[j]))
        vals.append(v)
    co=analyze(vals)
    if co is None: print(e,'NOREC');continue
    print(e,'3:',dict(sorted(newton(co,3,n).items())),'2:',dict(sorted(newton(co,2,n).items())),'5:',dict(sorted(newtonpi(co,(2,1),n).items())),flush=True)
