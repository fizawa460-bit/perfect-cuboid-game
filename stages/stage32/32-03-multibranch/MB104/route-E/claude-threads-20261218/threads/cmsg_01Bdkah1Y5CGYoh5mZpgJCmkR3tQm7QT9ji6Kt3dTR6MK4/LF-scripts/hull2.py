import numpy as np, math, sys, random
from hyp import *
def norm(v): return v/math.sqrt(-mink(v,v))
def build(P,L):
    n=len(P); H=[halfturn(p) for p in P]
    words=[(np.eye(3),-1)]; allw=[np.eye(3)]
    for _ in range(L):
        nw=[]
        for M,last in words:
            for k in range(n):
                if k==last: continue
                M2=M@H[k]; nw.append((M2,k)); allw.append(M2)
        words=nw
    return allw
def excess(z,Qn,x):
    ip=-(Qn[:,0]*z[0]+Qn[:,1]*z[1]-Qn[:,2]*z[2])
    return math.acosh(max(1,ip.min()))-x
def run(x,P,L,ns,rng):
    q=np.array([0,0,1.])
    allw=build(P,L)
    Qo=np.array([M@q for M in allw]); So=np.array([M@p for M in allw for p in P])
    R0=x+2
    Sn=So[So[:,2]<math.cosh(R0)]; Qn=Qo[Qo[:,2]<math.cosh(R0+x+2)]
    best=(-1e9,None)
    for _ in range(ns):
        i,j=rng.sample(range(len(Sn)),2)
        a=rng.random()
        z=norm(a*Sn[i]+(1-a)*Sn[j])
        if z[2]>math.cosh(x+0.5): continue
        e=excess(z,Qn,x)
        if e>best[0]: best=(e,(i,j,a))
    # refine along segment
    e,(i,j,a)=best
    for h in [0.01,0.001,1e-4]:
        for _ in range(50):
            for aa in (a-h,a+h):
                if 0<=aa<=1:
                    z=norm(aa*Sn[i]+(1-aa)*Sn[j]); ee=excess(z,Qn,x)
                    if ee>e: e,a=ee,aa
    return e
if __name__=="__main__":
    x=float(sys.argv[1]); n=int(sys.argv[2]); trials=int(sys.argv[3]); L=int(sys.argv[4])
    rng=random.Random(int(sys.argv[5]) if len(sys.argv)>5 else 1)
    pos=0
    for t in range(trials):
        P=[]
        while len(P)<n:
            u=rng.random()
            r = x*math.sqrt(rng.random()) if u<0.4 else x-rng.random()*min(2.0,x)
            r=max(0.05,min(r,x-1e-3))
            P.append(pt(r,rng.random()*2*math.pi))
        e=run(x,P,L,3000,rng)
        if e>1e-6: pos+=1
        print("trial %d excess=%.4f radii=%s"%(t,e,[round(math.acosh(p[2]),2) for p in P]),flush=True)
    print("positive:",pos,"/",trials)
