import numpy as np, math, sys, random
from hyp import *
from hull2 import build, excess, norm
ELL=math.acosh(1+math.sqrt(2))
def run(x,P,LS,LQ,ns,rng):
    q=np.array([0,0,1.])
    wS=build(P,LS); wQ=build(P,LQ)
    Qo=np.array([M@q for M in wQ]); So=np.array([M@p for M in wS for p in P])
    R0=x+2
    Sn=So[So[:,2]<math.cosh(R0)]; Qn=Qo[Qo[:,2]<math.cosh(R0+x+2)]
    best=(-1e9,None)
    for _ in range(ns):
        i,j=rng.sample(range(len(Sn)),2)
        a=rng.random()
        v=a*Sn[i]+(1-a)*Sn[j]
        if -mink(v,v)<=1e-12: continue
        z=norm(v)
        if z[2]>math.cosh(x+0.5): continue
        e=excess(z,Qn,x)
        if e>best[0]: best=(e,(i,j,a))
    e,(i,j,a)=best
    for h in [0.01,0.001,1e-4]:
        for _ in range(50):
            for aa in (a-h,a+h):
                if 0<=aa<=1:
                    z=norm(aa*Sn[i]+(1-aa)*Sn[j]); ee=excess(z,Qn,x)
                    if ee>e: e,a=ee,aa
    z=norm(a*Sn[i]+(1-a)*Sn[j])
    return e,z,Sn[i],Sn[j]
def config(x,n,rng,sep=ELL):
    while True:
        P=[]
        tries=0
        while len(P)<n and tries<1000:
            tries+=1
            u=rng.random()
            r = x*math.sqrt(rng.random()) if u<0.4 else x-rng.random()*min(2.0,x)
            r=max(0.05,min(r,x-1e-3))
            p=pt(r,rng.random()*2*math.pi)
            if all(dist(p,o)>=sep for o in P) and dist(p,np.array([0,0,1.]))>=sep: P.append(p)
        if len(P)==n: return P
if __name__=="__main__":
    x=float(sys.argv[1]); n=int(sys.argv[2]); trials=int(sys.argv[3]); LS=int(sys.argv[4]); LQ=int(sys.argv[5])
    rng=random.Random(int(sys.argv[6]))
    res=[]
    for t in range(trials):
        P=config(x,n,rng)
        e,z,a,b=run(x,P,LS,LQ,3000,rng)
        res.append((e,t,[round(math.acosh(p[2]),2) for p in P],round(math.acosh(z[2]),3)))
    res.sort()
    for r in res[-4:]: print(r)
    print("positive", sum(1 for r in res if r[0]>1e-6),"/",trials)
