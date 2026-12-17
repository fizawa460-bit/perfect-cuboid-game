import numpy as np, itertools
exec(open('fit2.py').read().split("names=list(F)")[0].replace("print('a0 = r2/4 ok')",""))
G={}
for k in range(0,4):
    for j in range(0,4):
        if k+j>3: continue
        if k>=0: G['n^%d*C%d'%(j,k)]=lambda n,k=k,j=j: n**j*sum(chi(d)*d**k for d in divs(n))
        G['n^%d*S%d'%(j,k)]=lambda n,k=k,j=j: n**j*sum(d**k for d in divs(n))
names=[g for g in G]
print(len(names))
def tryfit(data,maxb):
    ns=sorted(data);y=np.array([data[n] for n in ns],float)
    for b in range(1,maxb+1):
        res=[]
        for comb in itertools.combinations(names,b):
            A=np.array([[G[c](n) for c in comb] for n in ns],float)
            sol,_,rk,_=np.linalg.lstsq(A,y,rcond=None)
            if rk<b: continue
            err=np.max(np.abs(A@sol-y))
            if err<1e-6*max(y): res.append((err,comb,sol))
        if res: return b,res[:5]
    return None
for nm,d in [('a2',a2),('a4',a4)]:
    print(nm,tryfit(d,6))
