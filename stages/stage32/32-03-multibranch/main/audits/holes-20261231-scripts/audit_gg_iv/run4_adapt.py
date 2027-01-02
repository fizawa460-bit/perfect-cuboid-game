import numpy as np, pickle, itertools, cmath, sys, time
exec(open('invsearch.py').read())
import random
TOLS=[]
Bh=[(0,1),(1,0),(1,1),(-1,1),(1j,1),(-1j,1)]
INF=complex('inf')
def hom(z):
    v=np.array([1.0+0j,0j]) if z==INF else np.array([z,1.0+0j]); return v/np.linalg.norm(v)
def toc(v): return INF if abs(v[1])<1e-14*abs(v[0]) else v[0]/v[1]
def q_pre(p):
    s=cmath.sqrt(p*p-4); res=[]
    for w2 in ((p+s)/2,(p-s)/2):
        r=cmath.sqrt(w2); res+=[r,-r]
    return res
def simple_pts(Pc,Qc):
    W=np.polysub(np.polymul(np.polyder(Pc),Qc),np.polymul(Pc,np.polyder(Qc)))
    out=[]
    for i,(b0,b1) in enumerate(Bh):
        H=b1*Pc-b0*Qc; Ht=np.trim_zeros(H,'f')
        rts=list(np.roots(Ht))+[INF]*(4-(len(Ht)-1))
        # remove roots that are crit (double): F'(r)=0 <=> W(r)=0 roughly; cluster
        rts_f=[r for r in rts if r!=INF]
        simp=[]
        for r in rts:
            if r==INF:
                # crit at inf iff deg W<6
                Wt=np.trim_zeros(W,'f')
                if len(Wt)-1<6: continue
                if rts.count(INF)>1: continue
                simp.append(r); continue
            near=[s for s in rts_f if abs(s-r)<1e-4]
            if len(near)>1: continue
            simp.append(r)
        out+=[(i,r) for r in simp]
    return out
res=pickle.load(open(sys.argv[1],'rb'))
slack=int(sys.argv[2]) if len(sys.argv)>2 else 4
nleg=0; nwith=0; ninv=0; outside=[]; bad=0
t0=time.time()
random.seed(7)
items=[(tt,ci,pq) for tt,lst in res.items() for ci,pq in enumerate(lst)]
sel=random.sample(items,50)
for tt,ci0,PQ in sel:
  lst=[PQ]
  if True:
    for ci,(Pc,Qc) in enumerate(lst):
        S=simple_pts(Pc,Qc)
        if len(S)!=12: bad+=1; continue
        for tri in itertools.combinations(range(12),3):
            src=np.array([hom(S[i][1]) for i in tri])
            tgt=np.array([hom(2+0j),hom(-2+0j),hom(INF)])
            lam=mobmap((src[0][None],src[1][None],src[2][None]),(tgt[0][None],tgt[1][None],tgt[2][None]))[0]
            O=[]
            for i in range(12):
                if i in tri: continue
                p=toc(lam@hom(S[i][1]))
                O+=q_pre(p)
            O=np.array([hom(z) for z in O])
            nleg+=1
            D=np.abs(O[:,0,None]*O[None,:,1]-O[:,1,None]*O[None,:,0]); np.fill_diagonal(D,9)
            TOL=min(1e-5,D.min()/50); TOLS.append(TOL)
            f=search(O,slack)
            if f:
                nwith+=1; ninv+=len(f)
                for M in f:
                    if not inoct(M): outside.append((tt,ci,tri,M))
    print(tt,'legs so far',nleg,'with',nwith,'inv',ninv,'outside',len(outside),'t',round(time.time()-t0),flush=True)
print('TOTAL legs',nleg,'bad covers',bad,'legs with extra',nwith,'extra inv',ninv,'outside oct',len(outside))
print('TOL range',min(TOLS),max(TOLS)); pickle.dump(outside,open('/tmp/hole/audit_gg_iv/spot_adapt.pkl','wb'))
