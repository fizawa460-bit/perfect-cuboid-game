# All degree-4 covers F: P^1 -> P^1 branched only over B (octahedral 6 points), every crit point simple (index 2), 6 crit points.
import numpy as np, itertools, cmath, pickle, sys
from collections import Counter
exec(open('hurwitz4.py').read().split('tot=Counter()')[0])
types=[(1,1,1,1),(2,1,1),(2,2)]
def inv(a):
    r=[0]*4
    for i in range(4): r[a[i]]=i
    return tuple(r)
need={}
for tt in itertools.product(types,repeat=6):
    if sum(ind[t] for t in tt)!=6: continue
    seen=set();c=0
    for gs in itertools.product(*[cls[t] for t in tt]):
        prod=ID
        for g in gs: prod=mul(prod,g)
        if prod!=ID or not transitive(gs) or gs in seen: continue
        orb=set(tuple(mul(mul(h,g),inv(h)) for g in gs) for h in P); seen|=orb; c+=1
    if c: need[tt]=c
Bh=[(0,1),(1,0),(1,1),(-1,1),(1j,1),(-1j,1)]   # homogeneous [b0:b1] : value b0/b1
rng=np.random.default_rng(1)
def polyval(c,z): return np.polyval(c,z)
def build(tt):
    br=[i for i in range(6) if tt[i]!=(1,1,1,1)]
    A,Bv=br[0],br[1]; rest=br[2:]
    a0,a1=Bh[A]; b0,b1=Bh[Bv]
    Mi=np.linalg.inv(np.array([[a1,-a0],[b1,-b0]],dtype=complex))
    nvar=4+sum(ind[tt[c]] for c in rest)
    def PQ(x):
        u,s,e,f=x[:4]
        GA=np.array([u,s,1,0,0],dtype=complex); GB=np.array([0,0,e,f,1],dtype=complex)
        Pc=Mi[0,0]*GA+Mi[0,1]*GB; Qc=Mi[1,0]*GA+Mi[1,1]*GB
        return Pc,Qc
    def eqs(x):
        Pc,Qc=PQ(x); out=[]; k=4
        for c in rest:
            c0,c1=Bh[c]; H=c1*Pc-c0*Qc; dH=np.polyder(H)
            for _ in range(ind[tt[c]]):
                a=x[k];k+=1; out+= [polyval(H,a),polyval(dH,a)]
        if tt[A]==(2,2): out.append(x[1]**2-4*x[0])
        if tt[Bv]==(2,2): out.append(x[3]**2-4*x[2])
        return np.array(out)
    return nvar,PQ,eqs,rest,A,Bv
def newton(eqs,x,it=60):
    n=len(x)
    for _ in range(it):
        F=eqs(x)
        if not np.all(np.isfinite(F)): return None
        if np.linalg.norm(F)<1e-13: return x
        J=np.zeros((len(F),n),dtype=complex); h=1e-7
        for j in range(n):
            dx=np.zeros(n,dtype=complex); dx[j]=h
            J[:,j]=(eqs(x+dx)-F)/h
        try: d=np.linalg.lstsq(J,-F,rcond=None)[0]
        except Exception: return None
        x=x+d
        if np.linalg.norm(x)>1e6: return None
    return x if np.linalg.norm(eqs(x))<1e-10 else None
def critdata(Pc,Qc):
    W=np.polysub(np.polymul(np.polyder(Pc),Qc),np.polymul(Pc,np.polyder(Qc)))
    W=np.trim_zeros(W,'f')
    cps=list(np.roots(W))
    if len(W)-1<6: cps+= [complex('inf')]*(6-(len(W)-1))  # crit at infinity
    return cps
def val(Pc,Qc,z):
    if z==complex('inf'):
        return (Pc[0],Qc[0]) if abs(Qc[0])>1e-12 or abs(Pc[0])>1e-12 else (Pc[1],Qc[1])
    return (np.polyval(Pc,z),np.polyval(Qc,z))
def which(v):
    p,q=v; nv=np.hypot(abs(p),abs(q))
    for i,(b0,b1) in enumerate(Bh):
        if abs(p*b1-q*b0)/nv/np.hypot(abs(b0),abs(b1))<1e-6: return i
    return None
def jinv(z):
    a,b,c,d=z
    if any(w==complex('inf') for w in z): return None
    l=(a-c)*(b-d)/((a-d)*(b-c))
    return 256*(l*l-l+1)**3/(l*l*(l-1)**2)
def invariant(cps,labs):
    # Mobius-invariant: for every 4-subset of crit pts, (sorted labels, j). Move a finite generic point to avoid inf issue: use homogeneous cross ratio.
    def cr(p):
        def h(z): return (1.0+0j,0j) if z==complex('inf') else (z,1.0+0j)
        H=[h(z) for z in p]
        def det(u,v): return u[0]*v[1]-u[1]*v[0]
        return det(H[0],H[2])*det(H[1],H[3])/(det(H[0],H[3])*det(H[1],H[2]))
    out=[]
    for S in itertools.combinations(range(6),4):
        l=cr([cps[i] for i in S]); j=256*(l*l-l+1)**3/(l*l*(l-1)**2)
        jj=j/(1+abs(j))
        out.append((tuple(sorted(labs[i] for i in S)),round(jj.real,5),round(jj.imag,5)))
    return tuple(sorted(out))
def fibre_mults(Pc,Qc,i):
    b0,b1=Bh[i]; H=b1*Pc-b0*Qc; Ht=np.trim_zeros(H,'f')
    if len(Ht)==0: return None
    r=list(np.roots(Ht)); ninf=4-(len(Ht)-1)
    used=[False]*len(r); ms=[]
    for a in range(len(r)):
        if used[a]: continue
        cl=[b for b in range(len(r)) if not used[b] and abs(r[b]-r[a])<1e-3*(1+abs(r[a]))]
        for b in cl: used[b]=True
        ms.append(len(cl))
    if ninf: ms.append(ninf)
    return sorted(ms,reverse=True)
def valid(Pc,Qc,tt):
    for i in range(6):
        ms=fibre_mults(Pc,Qc,i)
        if ms is None or tuple(ms)!=tt[i] and not (tt[i]==(1,1,1,1) and ms==[1,1,1,1]): return False
    return True
res={}
tot=0
for tt,cnt in sorted(need.items()):
    nvar,PQ,eqs,rest,A,Bv=build(tt)
    found={}
    tries=0
    while len(found)<cnt and tries<(40000 if tt==((2,1,1),)*6 else 6000):
        tries+=1
        x0=(rng.normal(size=nvar)+1j*rng.normal(size=nvar))*rng.choice([0.5,1,2,4])
        x=newton(eqs,x0)
        if x is None: continue
        Pc,Qc=PQ(x)
        if abs(x[0])<1e-8 or abs(x[2])<1e-8: continue
        if not valid(Pc,Qc,tt): continue
        cps=critdata(Pc,Qc)
        if len(cps)!=6: continue
        fin=[c for c in cps if c!=complex('inf')]
        ok=True
        for i in range(len(fin)):
            for j in range(i):
                if abs(fin[i]-fin[j])<1e-5: ok=False
        if not ok or len(fin)<5: continue
        labs=[which(val(Pc,Qc,c)) for c in cps]
        if None in labs: continue
        cc=Counter(labs)
        if any(cc[i]!=ind[tt[i]] for i in range(6)): continue
        key=invariant(cps,labs)
        if key not in found: found[key]=(Pc,Qc)
    if len(found)!=cnt: print('MISMATCH',tt,len(found),cnt,tries,flush=True)
    res[tt]=list(found.values()); tot+=len(found)
print('total covers',tot)
pickle.dump(res,open('covers4s.pkl','wb'))
