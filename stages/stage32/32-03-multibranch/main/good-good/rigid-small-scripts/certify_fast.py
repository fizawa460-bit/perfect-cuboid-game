# Faster ping-pong search (numpy): for each candidate pair (g,h) of loxodromic words, try a small grid of
# Apollonian disk radii and test pairwise disjointness of the 4 disks.  Pairs ordered by total length.
import sys, os, pickle, math, cmath, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from schottky import M, mul, inv, loxodromic
def fixmu(A):
    a,b,c,d=A[0][0],A[0][1],A[1][0],A[1][1]
    t=a+d; disc=cmath.sqrt(t*t-4); l1=(t+disc)/2; l2=(t-disc)/2
    if abs(l1)<abs(l2): l1,l2=l2,l1
    return (l1-d)/c,(l2-d)/c,abs(l2/l1)
def diskset(A,G):
    pp,pm,mu=fixmu(A)
    rhos=np.exp(np.log(mu)*(1-np.arange(1,G)/G))
    out=[]
    for rho in rhos:
        R=rho/mu*(1-1e-9)
        c1=(pp-rho*rho*pm)/(1-rho*rho); r1=rho*abs(pp-pm)/abs(1-rho*rho)
        t=1/R; c2=(pm-t*t*pp)/(1-t*t); r2=t*abs(pp-pm)/abs(1-t*t)
        if abs(c1-c2)>(r1+r2)*(1+1e-6): out.append((c1,r1,c2,r2))
    return np.array(out) if out else None
def ok(DA,DB):
    if DA is None or DB is None: return False
    a1=DA[:,None,0];ar1=DA[:,None,1].real;a2=DA[:,None,2];ar2=DA[:,None,3].real
    b1=DB[None,:,0];br1=DB[None,:,1].real;b2=DB[None,:,2];br2=DB[None,:,3].real
    m=1+1e-6
    good=(abs(a1-b1)>(ar1+br1)*m)&(abs(a1-b2)>(ar1+br2)*m)&(abs(a2-b1)>(ar2+br1)*m)&(abs(a2-b2)>(ar2+br2)*m)
    return bool(good.any())
def words(groups,L):
    out=[]
    def rec(w,last,mat,ln):
        if ln>0: out.append((w,mat))
        if ln==L: return
        for gi,grp in enumerate(groups):
            if gi==last: continue
            for n,g in grp: rec(w+n,gi,mul(mat,g),ln+1)
    rec('',-1,[[1,0],[0,1]],0); return out
def analyze(H1,H2,L=4,trials=3,G=14,seed=7,maxtot=None):
    W0=[(w,m) for w,m in words([H1,H2],L) if loxodromic(m) and abs(m[1][0])>1e-10]
    if not W0: return ('no loxodromic',None)
    rnd=random.Random(seed)
    for t in range(trials):
        P=[[complex(rnd.gauss(0,1),rnd.gauss(0,1)) for _ in range(2)] for _ in range(2)]
        det=P[0][0]*P[1][1]-P[0][1]*P[1][0]; s=cmath.sqrt(det); P=[[x/s for x in r] for r in P]; Pi=inv(P)
        W=[(w,mul(mul(P,m),Pi)) for w,m in W0]
        W=[(w,m,diskset(m,G)) for w,m in W if abs(m[1][0])>1e-10]
        W=[x for x in W if x[2] is not None]
        W.sort(key=lambda x:len(x[0]))
        for tot in range(2,2*L+1):
            if maxtot and tot>maxtot: break
            for i,(wa,ma,da) in enumerate(W):
                la=len(wa)
                if la>tot: break
                for wb,mb,db in W[i+1:]:
                    if la+len(wb)!=tot: continue
                    if ok(da,db): return ('free pair',(tot,wa,wb))
    return ('no certificate up to length %d'%L,None)
def lift(u): return M([complex(x) for x in u])
if __name__=='__main__':
    data=pickle.load(open(sys.argv[1],'rb')); L=int(os.environ.get('L','4'))
    import collections; stat=collections.Counter(); worst=0
    for name,targets,n,real,c,O in data:
        if n or real: continue
        if np.any(np.abs(np.abs(O**2)-1)<1e-8): stat['H1 meets H2 (excluded)']+=1; continue
        H1=[(x,lift(e)) for x,e in zip('abc',np.eye(3))]
        H2=[(x,lift(O[:,j])) for x,j in zip('xyz',range(3))]
        r=analyze(H1,H2,L=L)
        stat[r[0] if r[1] is None else 'free pair']+=1
        if r[1]: worst=max(worst,r[1][0])
        print(name,[round(t,4) for t in targets],r,flush=True)
    print(dict(stat),'max total length',worst,flush=True)
