import numpy as np, math, sys, random, itertools
from hyp import *
from hull2 import build, excess, norm
from hull3 import run, ELL
def rot(p,ang):
    # rotation about point p by angle ang: conjugate rotation about origin
    c,s=math.cos(ang),math.sin(ang)
    R0=np.array([[c,-s,0],[s,c,0],[0,0,1.]])
    # boost taking origin to p
    r=math.acosh(p[2]); th=math.atan2(p[1],p[0])
    Rt=np.array([[math.cos(th),-math.sin(th),0],[math.sin(th),math.cos(th),0],[0,0,1]])
    B=np.array([[math.cosh(r),0,math.sinh(r)],[0,1,0],[math.sinh(r),0,math.cosh(r)]])
    T=Rt@B@Rt.T
    return T@R0@np.linalg.inv(T)
def vertices(Rmax):
    o=np.array([0,0,1.]); v1=pt(ELL,0)
    gens=[rot(o,2*math.pi/8),rot(o,-2*math.pi/8),rot(v1,2*math.pi/8),rot(v1,-2*math.pi/8)]
    seen={}; key=lambda v:(round(v[0],6),round(v[1],6))
    frontier=[o,v1]; seen[key(o)]=o; seen[key(v1)]=v1
    while frontier:
        nf=[]
        for v in frontier:
            # neighbors: rotate v1-direction around v: use group closure by applying gens to v
            for g in gens:
                w=g@v
                if w[2]<math.cosh(Rmax) and key(w) not in seen:
                    seen[key(w)]=w; nf.append(w)
        frontier=nf
    return list(seen.values())
if __name__=="__main__":
    x=float(sys.argv[1]); n=int(sys.argv[2]); dmax=float(sys.argv[3]); trials=int(sys.argv[4]); seed=int(sys.argv[5]); SEP=float(sys.argv[6]) if len(sys.argv)>6 else ELL
    V=vertices(x)
    print("vertices within x:",len(V))
    band=[v for v in V if x-math.acosh(v[2])<dmax and math.acosh(v[2])>=ELL]
    band.sort(key=lambda v:math.atan2(v[1],v[0]))
    print("band vertices:",len(band))
    rng=random.Random(seed); best=(-9,None)
    for t in range(trials):
        i=rng.randrange(len(band)); k=rng.randint(n,3*n)
        cl=[band[(i+j)%len(band)] for j in range(k)]
        P=rng.sample(cl,n)
        if min(dist(P[a],P[b]) for a in range(n) for b in range(a))<SEP-1e-9: continue
        e=run(x,P,4,6,1500,rng)[0]
        if e>best[0]: best=(e,P); print(t,"excess %.4f depths %s"%(e,[round(x-math.acosh(p[2]),3) for p in P]),flush=True)
    np.save("lat_best_%g_%d_%g.npy"%(x,n,SEP),np.array(best[1]))
