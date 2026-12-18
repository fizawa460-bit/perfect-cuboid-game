# Independent geometry audit for Lemma G-disk / C0' (hyperboloid model, SO(2,1)); no project imports.
import numpy as np, math, itertools
pi=math.pi
l=math.acosh(1+math.sqrt(2))                     # edge length of the {3,8} tiling (angles pi/4)
Rc=math.acosh(1/(math.tan(pi/8)*math.tan(pi/3)))  # circumradius
rin=math.acosh(math.cosh(Rc)/math.cosh(l/2))      # inradius
J=np.diag([1.0,-1.0,-1.0])
def P(r,th): return np.array([math.cosh(r),math.sinh(r)*math.cos(th),math.sinh(r)*math.sin(th)])
O=np.array([1.0,0,0])
def d(p,q): return math.acosh(max(1.0,float(p@J@q)))
def dv(p,Q): return np.arccosh(np.maximum(1.0,Q@J@p))
def rot(th):
    c,s=math.cos(th),math.sin(th); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def boost(t):
    c,s=math.cosh(t),math.sinh(t); return np.array([[c,s,0],[s,c,0],[0,0,1]])
R8=rot(pi/4); B=boost(l/2); H=B@rot(pi)@np.linalg.inv(B)   # half-turn about M=(l/2,0)
v1=O; v2=boost(l)@O; M=B@O
# --- enumerate Delta(2,3,8)^+ elements k with d(v1,k v1) <= DMAX via BFS with generous pruning
DMAX=4.2; PRUNE=7.5
def key(A): return tuple(np.round(A,6).flatten())
elems={key(np.eye(3)):np.eye(3)}; fr=[np.eye(3)]
while fr:
    nf=[]
    for A in fr:
        for g in (R8,R8.T,H):
            C=A@g
            if d(O,C@O)>PRUNE: continue
            k=key(C)
            if k not in elems: elems[k]=C; nf.append(C)
    fr=nf
E=[A for A in elems.values() if d(O,A@O)<=DMAX]
# completeness check: each image vertex should carry exactly 8 elements
from collections import Counter
cnt=Counter(tuple(np.round(A@O,5)) for A in E)
print("elements with d(v1,kv1)<=%.1f: %d, distinct vertices %d, multiplicities %s"%(DMAX,len(E),len(cnt),set(cnt.values())))
# --- C0': lens boundary sampling (displacement is convex -> max on boundary)
def lens_boundary(rg,n=4000):
    # arcs of circle about v1 inside B(v2,rg) and about v2 inside B(v1,rg)
    pts=[]
    for c,o in ((v1,v2),(v2,v1)):
        # parametrize circle about c: c = boost(x)O
        x=0.0 if c is v1 else l
        for th in np.linspace(0,2*pi,n,endpoint=False):
            p=boost(x)@P(rg,th)
            if d(p,o)<=rg+1e-12: pts.append(p)
    return np.array(pts)
def c0(rg):
    Lb=lens_boundary(rg); res=[]
    for A in E:
        if np.allclose(A,np.eye(3),atol=1e-8): continue
        disp=dv(None,None) if False else np.arccosh(np.maximum(1.0,np.einsum('ij,ij->i',(Lb@A.T)@J,Lb)))
        res.append((float(disp.max()),d(M,A@M),A))
    res.sort(key=lambda t:t[0]); return res
for rg in (1.0,1.2):
    res=c0(rg); C=math.asinh(math.sin(pi/8)*math.sinh(rg))
    print("rg=%.2f  2C=%.5f  smallest lens max-displacements:"%(rg,2*C),[round(r[0],4) for r in res[:12]])
    print("   d(M,kM) of the 12 smallest:",[round(r[1],4) for r in res[:12]])
    # all k with d(M,kM)<1.1284 (the orbit step), how many?
    small=[r for r in res if r[1]<1.12]
    print("   #k!=1 with d(M,kM)<1.12: %d ; their lens maxima:"%len(small),sorted(round(r[0],4) for r in small))
    print("   orbit distances of M below 1.6:",sorted(set(round(d(M,A@M),4) for A in E if d(M,A@M)<1.6)))
