# All degree-m covers F: P^1->P^1 branched over B={0,inf,1,-1,i,-i}, all crit simple.
# Batched Newton; one representative ordered type tuple per orbit of OCT x conj; completeness certified by matching Hurwitz count per tuple.
import numpy as np, itertools, pickle, sys, time, math
from collections import Counter
m=int(sys.argv[1]); TL=float(sys.argv[2]) if len(sys.argv)>2 else 600
_h=pickle.load(open(f'/tmp/gg2/fork_gap624/hurcls_js{m}.pkl','rb'))
def _ct(j): return (2,)*j+(1,)*(m-2*j)
hur={tuple(_ct(j) for j in js):int(round(v)) for js,v in _h.items()}
ind={(1,)*m:0}
for t in hur:
    for c in t: ind[c]=sum(x-1 for x in c)
Bh=[(0,1),(1,0),(1,1),(-1,1),(1j,1),(-1j,1)]
Bv=[0,np.inf,1,-1,1j,-1j]
def pos(v):
    for i,b in enumerate(Bv):
        if (b==np.inf and v==np.inf) or (b!=np.inf and v!=np.inf and abs(v-b)<1e-9): return i
    raise
def mob(M,v):
    a,b,c,d=M
    if v==np.inf: return a/c if c!=0 else np.inf
    den=c*v+d
    return np.inf if abs(den)<1e-12 else (a*v+b)/den
gens=[(1j,0,0,1),(1,1,-1,1)]
perms=set([tuple(range(6))]); frontier=list(perms)
gp=[tuple(pos(mob(g,v)) for v in Bv) for g in gens]
conj=tuple(pos(np.conj(v) if v!=np.inf else v) for v in Bv); gp.append(conj)
while frontier:
    new=[]
    for p in frontier:
        for g in gp:
            q=tuple(g[p[i]] for i in range(6))
            if q not in perms: perms.add(q); new.append(q)
    frontier=new
assert len(perms)==48
# group elements as (matrix, conjflag) with their position permutation
gm=[(np.array([[1j,0],[0,1]]),False),(np.array([[1,1],[-1,1]],complex),False),(np.eye(2,dtype=complex),True)]
def gperm(E):
    Mt,cf=E; out=[]
    for v in Bv:
        w=(np.conj(v) if (cf and v!=np.inf) else v)
        out.append(pos(mob((Mt[0,0],Mt[0,1],Mt[1,0],Mt[1,1]),w)))
    return tuple(out)
elems={gperm((np.eye(2,dtype=complex),False)):(np.eye(2,dtype=complex),False)}
fr=list(elems.values())
while fr:
    nw=[]
    for E in fr:
        for g in gm:
            Mn=g[0]@(np.conj(E[0]) if g[1] else E[0]); E2=(Mn,g[1]^E[1])
            p=gperm(E2)
            if p not in elems: elems[p]=E2; nw.append(E2)
    fr=nw
assert len(elems)==48
def act(p,tt):  # point i -> p[i]; new tuple has type tt[i] at p[i]
    out=[None]*6
    for i in range(6): out[p[i]]=tt[i]
    return tuple(out)
reps={}
for tt in hur:
    key=min(act(p,tt) for p in perms)
    reps.setdefault(key,[]).append(tt)
for k in reps:
    for tt in reps[k]: assert hur[tt]==hur[k]
print('m',m,'ordered tuples',len(hur),'orbits',len(reps),'covers to find',sum(hur[k] for k in reps),flush=True)
rng=np.random.default_rng(12345)
def setup(tt):
    br=[i for i in range(6) if ind[tt[i]]>0]
    A,Bb=br[0],br[1]
    a0,a1=Bh[A]; b0,b1=Bh[Bb]
    M=np.array([[a1,-a0],[b1,-b0]],dtype=complex); Mi=np.linalg.inv(M)
    rest=[]
    for c in range(6):
        k=ind[tt[c]]-(1 if c in (A,Bb) else 0)
        v0,v1=Bh[c]; wn=M[0,0]*v0+M[0,1]*v1; wd=M[1,0]*v0+M[1,1]*v1
        for _ in range(k): rest.append((c,wn,wd))   # H = wd*G_A - wn*G_B
    return A,Bb,M,Mi,rest
def newton_batch(rest,N,it=60):
    na=m-2
    fib={}
    for (c,wn,wd) in rest: fib.setdefault(c,[0,wn,wd]); fib[c][0]+=1
    fl=[(k,wn,wd) for c,(k,wn,wd) in sorted(fib.items())]
    nv=2*na+sum(k for k,_,_ in fl)
    sc=rng.choice([0.3,1,3],size=(N,1))
    X=(rng.normal(size=(N,nv))+1j*rng.normal(size=(N,nv)))*sc
    def F(X):
        a=X[:,:na]; b=X[:,na:2*na]
        GA=np.concatenate([np.zeros((N,2)),np.ones((N,1)),a],1)
        GB=np.concatenate([np.ones((N,1)),b,np.zeros((N,2))],1)
        out=[]; p=2*na
        for k,wn,wd in fl:
            d=X[:,p:p+k]; p+=k
            D=np.concatenate([d,np.ones((N,1))],1)          # ascending, monic deg k
            D2=np.zeros((N,2*k+1),complex)
            for i in range(k+1):
                D2[:,i:i+k+1]+=D[:,i:i+1]*D
            if abs(wn)<1e-14:     # fibre A: divide out the normalized double point y^2
                H=np.concatenate([GA[:,2:],np.zeros((N,2))],1)*wd; deg=m-2
            else:
                H=(wd*GA-wn*GB).copy(); deg=m
            for top in range(deg,2*k-1,-1):
                cf=H[:,top:top+1]
                H[:,top-2*k:top+1]-=cf*D2
            out.append(H[:,:2*k])
        return np.concatenate(out,1)
    alive=np.ones(N,bool); h=1e-7
    for _ in range(it):
        Fv=F(X)
        J=np.empty((N,nv,nv),complex)
        for j in range(nv):
            Xp=X.copy(); Xp[:,j]+=h
            J[:,:,j]=(F(Xp)-Fv)/h
        bad=~np.all(np.isfinite(Fv),1)|~np.all(np.isfinite(J.reshape(N,-1)),1)
        alive&=~bad
        X[bad]=0; J[bad]=np.eye(nv); Fv[bad]=0
        try:
            d=np.linalg.solve(J,-Fv[:,:,None])[:,:,0]
        except np.linalg.LinAlgError:
            d=np.zeros_like(X)
            for i in range(N):
                try: d[i]=np.linalg.lstsq(J[i],-Fv[i],rcond=None)[0]
                except Exception: alive[i]=False
        nd=np.abs(d).max(1,keepdims=True); d=np.where(nd>5,d*5/nd,d)
        X=X+d
        alive&=np.abs(X).max(1)<1e6
    Fv=F(X)
    res=np.abs(Fv).max(1)/(1+np.abs(X).max(1))
    return X[alive&(res<1e-11)]
def polyH(c0,c1,P,Q): return c1*P-c0*Q     # descending coeffs
def roots_mult(H,want=None):
    # want = number of double roots expected in this fibre; merge the 'want' closest disjoint pairs,
    # requiring a clear gap (closest non-merged distance > 100 x largest merged distance).
    Ht=np.trim_zeros(H,'f'); deg=len(Ht)-1
    r=np.roots(Ht) if deg>0 else np.array([],complex); n=len(r); out=[]
    inf_mult=m-deg
    if want is None: want=0
    want_fin=want-(1 if inf_mult==2 else 0)
    if inf_mult>2 or want_fin<0: return [(0,99)]
    pairs=sorted((abs(r[i]-r[j])/(1+abs(r[i])),i,j) for i in range(n) for j in range(i))
    used=set(); merged=[]; dmax=0
    for dd,i,j in pairs:
        if len(merged)==want_fin: break
        if i in used or j in used: continue
        merged.append((i,j)); used|={i,j}; dmax=max(dmax,dd)
    if len(merged)<want_fin: return [(0,99)]
    rest=[i for i in range(n) if i not in used]
    # gap check
    dmin=np.inf
    for dd,i,j in pairs:
        if (i,j) in merged: continue
        dmin=dd; break
    if want_fin>0 and not (dmax<1e-5 and dmin>100*dmax): return [(0,99)]
    for i,j in merged: out.append(((r[i]+r[j])/2,2))
    for i in rest: out.append((r[i],1))
    if inf_mult>0: out.append((np.inf,inf_mult))
    return out
def refine_simple(H,z):
    d=np.polyder(H)
    for _ in range(5): z=z-np.polyval(H,z)/np.polyval(d,z)
    return z
combos22=None
def cr(p):
    def h(z): return (1.0+0j,0j) if z==np.inf else (z,1.0+0j)
    H=[h(z) for z in p]
    def det(u,v): return u[0]*v[1]-u[1]*v[0]
    return det(H[0],H[2])*det(H[1],H[3])/(det(H[0],H[3])*det(H[1],H[2]))
G=np.exp(1j*np.arange(12)*0.7)*(1+0.1*np.arange(12))
_SUB=None
def key_of(pts,labs):
    # vectorized version of fork_m5's key (same formula)
    global _SUB
    n=len(pts)
    if _SUB is None or _SUB.shape[0]!=len(list(itertools.combinations(range(n),4))):
        _SUB=np.array(list(itertools.combinations(range(n),4)))
    H=np.array([(1.0+0j,0j) if z==np.inf else (z,1.0+0j) for z in pts])
    def det(a,b): return H[a,0]*H[b,1]-H[a,1]*H[b,0]
    a,b,c,d=_SUB.T
    l=det(a,c)*det(b,d)/(det(a,d)*det(b,c))
    j=(l*l-l+1)**3/(l*l*(l-1)**2); j=j/(1+np.abs(j))
    w=np.prod(G[np.array(labs)[_SUB]],axis=1)
    return (j*w).sum()
def analyse(X,tt,A,Bb,M,Mi):
    na=m-2
    a=X[:na]; b=X[na:2*na]
    if abs(a[-1])<1e-6 or abs(b[-1])<1e-6: return None
    GA=np.concatenate([[0,0,1],a])[::-1]; GB=np.concatenate([[1],b,[0,0]])[::-1]
    P=Mi[0,0]*GA+Mi[0,1]*GB; Q=Mi[1,0]*GA+Mi[1,1]*GB
    return analysePQ(P,Q,tt)
def analysePQ(P,Q,tt):
    pts=[];labs=[];simple=[]
    for c in range(6):
        H=polyH(*Bh[c],P,Q)
        rm=roots_mult(H,sum(1 for x in tt[c] if x==2))
        ms=tuple(sorted([k for _,k in rm],reverse=True))
        if ms!=tt[c]: return None
        for z,k in rm:
            if k==1:
                z=refine_simple(H,z); simple.append(z); pts.append(z); labs.append(c)
            else:
                if z!=np.inf:
                    d1=np.polyder(H); d2=np.polyder(d1)
                    for _ in range(6): z=z-np.polyval(d1,z)/np.polyval(d2,z)
                pts.append(z); labs.append(6+c)
    if len(pts)!=4*m+2: return None
    fin=[z for z in pts if z!=np.inf]
    for i in range(len(fin)):
        for j in range(i):
            if abs(fin[i]-fin[j])<1e-5*(1+abs(fin[i])): return None
    return P,Q,simple,pts,labs
out={}
t0=time.time()
def setupAB(tt,A,Bb):
    a0,a1=Bh[A]; b0,b1=Bh[Bb]
    M=np.array([[a1,-a0],[b1,-b0]],dtype=complex); Mi=np.linalg.inv(M)
    rest=[]
    for c in range(6):
        k=ind[tt[c]]-(1 if c in (A,Bb) else 0)
        v0,v1=Bh[c]; wn=M[0,0]*v0+M[0,1]*v1; wd=M[1,0]*v0+M[1,1]*v1
        for _ in range(k): rest.append((c,wn,wd))
    return A,Bb,M,Mi,rest
def tt_short(tt): return [sum(x==2 for x in c) for c in tt]
ONLY=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 and ',' in sys.argv[3] else None
MAXCNT=int(sys.argv[3]) if len(sys.argv)>3 and ',' not in sys.argv[3] else None
for k in sorted(reps,key=lambda k:hur[k]):
    if ONLY is not None and tt_short(k)!=ONLY: continue
    if MAXCNT is not None and hur[k]>MAXCNT: continue
    tt=k; cnt=hur[tt]
    br=[i for i in range(6) if ind[tt[i]]>0]
    norms=[setupAB(tt,A,B2) for A in br for B2 in br if A!=B2]
    stab=[E for p,E in elems.items() if act(p,tt)==tt]
    found=[]; seenab=set(); tries=0; t1=time.time(); it=0
    def add(P,Q):
        r=analysePQ(P,Q,tt)
        if r is None: return False
        kv=key_of(r[3],r[4])
        if any(abs(kv-f[0])<1e-6*(1+abs(kv)) for f in found): return False
        found.append((kv,r)); return True
    while len(found)<cnt and time.time()-t1<TL:
        A,Bb,M,Mi,rest=norms[it%len(norms)]; it+=1
        Xs=newton_batch(rest,2000); tries+=2000
        for X in Xs:
            abk=(A,Bb)+tuple(np.round(X[:2*(m-2)],6))
            if abk in seenab: continue
            seenab.add(abk)
            r=analyse(X,tt,A,Bb,M,Mi)
            if r is None: continue
            if add(r[0],r[1]):
                P0,Q0=r[0],r[1]
                for Mt,cf in stab:
                    Pc,Qc=(np.conj(P0),np.conj(Q0)) if cf else (P0,Q0)
                    add(Mt[0,0]*Pc+Mt[0,1]*Qc, Mt[1,0]*Pc+Mt[1,1]*Qc)
        if len(found)>cnt: break
        if it%25==0: print('  ..',tt_short(tt),len(found),cnt,tries,round(time.time()-t1,1),flush=True)
    st='OK' if len(found)==cnt else 'MISMATCH'
    print(st,tt,len(found),cnt,tries,'norms',len(norms),'stab',len(stab),round(time.time()-t1,1),flush=True)
    out[tt]=[(f[1][0],f[1][1],f[1][2]) for f in found]
    pickle.dump({'reps':reps,'covers':out},open(f'/tmp/gg2/fork_gap624/covers{m}'+('' if ONLY is None else '_'+''.join(map(str,ONLY)))+('' if MAXCNT is None else f'_le{MAXCNT}')+'.pkl','wb'))
print('found',sum(len(v) for v in out.values()),'need',sum(hur[k] for k in reps),'time',round(time.time()-t0,1))
