import numpy as np, itertools
a0={9:1,17:2,21:0,25:3,33:0,41:2,45:2,49:1,53:2}
a2={9:16,13:66,17:152,21:288,25:552,29:866,33:1200,37:1842,41:2600,45:3218,49:4416,53:5666}
a4={17:503,21:2670,25:8700,33:58767,41:248492,45:455090,49:790020,53:1304818,57:2080941}
def chi(d): return 0 if d%2==0 else (1 if d%4==1 else -1)
def divs(n): return [d for d in range(1,n+1) if n%d==0]
def r2(n): return 4*sum(chi(d) for d in divs(n))
for n,v in a0.items(): assert v==r2(n)//4,(n,v,r2(n))
print('a0 = r2/4 ok')
F={}
for k in range(0,5):
    F['chi_d d^%d'%k]=lambda n,k=k: sum(chi(d)*d**k for d in divs(n))
    F['chi_n/d d^%d'%k]=lambda n,k=k: sum(chi(n//d)*d**k for d in divs(n))
    F['sig%d'%k]=lambda n,k=k: sum(d**k for d in divs(n))
    F['n^%d'%k]=lambda n,k=k: n**k
    F['r2 n^%d'%k]=lambda n,k=k: r2(n)*n**k
names=list(F)
def tryfit(data,maxb=4):
    ns=sorted(data);y=np.array([data[n] for n in ns],float)
    best=[]
    for b in range(1,maxb+1):
        for comb in itertools.combinations(names,b):
            A=np.array([[F[c](n) for c in comb] for n in ns],float)
            sol,res,rk,_=np.linalg.lstsq(A,y,rcond=None)
            if rk<b: continue
            err=np.max(np.abs(A@sol-y))
            if err<1e-6*max(y): best.append((err,comb,sol))
        if best: break
    best.sort(key=lambda t:t[0]);return best[:5]
for nm,d in [('a2',a2),('a4',a4)]:
    print(nm)
    for e,c,s in tryfit(d): print(e,c,s)
