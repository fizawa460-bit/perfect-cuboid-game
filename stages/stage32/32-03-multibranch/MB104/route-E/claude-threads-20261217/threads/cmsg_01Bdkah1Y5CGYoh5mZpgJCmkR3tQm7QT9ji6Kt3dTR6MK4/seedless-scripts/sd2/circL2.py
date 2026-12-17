# Closed walks of length L in X (developed along the D'-side): tiling path o=x0..x_L=gamma*o, gamma in Gamma0.
# Fan size j_i = angle (in star positions) at x_i on one side. Lists cyclic j-sequences with j>=2 and Q=6+L-m>0.
import numpy as np, math, collections, sys
from tiling import *
L=int(sys.argv[1]); D=float(sys.argv[2]); ALL=len(sys.argv)>3 and sys.argv[3]=='all'
els,bad=build(D); print("elements",len(els),"inconsistent",bad)
u0=B@o
Rk=[np.linalg.matrix_power(R,k) for k in range(8)]
vid={}; vM={}
for M,O in els:
    k=key(M@o)
    if k not in vid: vid[k]=len(vid); vM[vid[k]]=M
nbr={}   # vertex -> list of 8 neighbour ids in ccw order (None if outside)
for v,M in vM.items():
    nbr[v]=[vid.get(key(M@Rk[k]@u0)) for k in range(8)]
posd={v:{w:k for k,w in enumerate(nb) if w is not None} for v,nb in nbr.items()}
i0=vid[key(o)]
res=collections.Counter(); dropped=0; ngam=0
Dmax=math.cosh(L*LMIN)+1e-6
for M,O in els:
    if not np.array_equal(O,np.eye(3,dtype=int)): continue
    if (M@o)[0]>Dmax: continue
    ngam+=1
    t=vid[key(M@o)]
    typ="id" if abs(np.trace(M)-3)<1e-6 else ("ell" if np.trace(M)<3 else "hyp%.3f"%math.acosh((np.trace(M)-1)/2))
    dt={t:0}; q=collections.deque([t])
    while q:
        x=q.popleft()
        if dt[x]>=L: continue
        for y in nbr.get(x,[]):
            if y is not None and y not in dt: dt[y]=dt[x]+1; q.append(y)
    paths=[[i0]]
    for s in range(L):
        paths=[p+[y] for p in paths for y in nbr[p[-1]] if y is not None and dt.get(y,99)<=L-s-1]
    Minv=np.linalg.inv(M)
    for p in paths:
        if p[-1]!=t: continue
        prev=vid.get(key(Minv@vM[p[-2]]@o)); nxt=vid.get(key(M@vM[p[1]]@o))
        seq=[prev]+p+[nxt]; js=[]; ok=True
        for k in range(L):
            a_,c,b_=seq[k],seq[k+1],seq[k+2]
            if c not in posd or a_ not in posd[c] or b_ not in posd[c]: ok=False;break
            js.append((posd[c][b_]-posd[c][a_])%8)
        if not ok: dropped+=1; continue
        if 0 in js: continue
        for jj in (tuple(js),tuple(8-x for x in js)):
            if not ALL:
                if min(jj)<2: continue
                if 6+L-sum(x-2 for x in jj)<=0: continue
            m=sum(x-2 for x in jj)
            rots=[jj[i:]+jj[:i] for i in range(L)]; rr=jj[::-1]; rots+=[rr[i:]+rr[:i] for i in range(L)]
            res[(typ,min(rots))]+=1
print("gammas",ngam,"dropped",dropped)
for k in sorted(res,key=lambda k:(-(6+L-sum(x-2 for x in k[1])),k)):
    m=sum(x-2 for x in k[1]); print(k,res[k],"m=",m,"Q=",6+L-m,"Q/L=%.3f"%((6+L-m)/L))
