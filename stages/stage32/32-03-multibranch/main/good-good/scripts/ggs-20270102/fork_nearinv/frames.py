# Compact case, H2 = V4 with axes through P. Each axis of H2 must be (by Theorem C + trig classification) of type
# A5 {cos pi/5, 1/2, cos 2pi/5} or S4' {cos pi/4, 1/2, 1/2} (signed, permuted), or perpendicular to some L_i (zero coordinate).
# At most one axis can be of the last kind (shown by hand). Enumerate orthonormal frames and the size of <H1,H2>.
import numpy as np, itertools, math
c=math.cos
T=[(c(math.pi/5),0.5,c(2*math.pi/5)),(c(math.pi/4),0.5,0.5)]
D=set()
for t in T:
    for p in itertools.permutations(t):
        for s in itertools.product([1,-1],repeat=3):
            v=tuple(round(s[i]*p[i],12) for i in range(3))
            # axis up to sign
            if v[next(i for i in range(3) if abs(v[i])>1e-9)]<0: v=tuple(-x for x in v)
            D.add(v)
D=[np.array(v) for v in D]
def R(v): v=v/np.linalg.norm(v); return 2*np.outer(v,v)-np.eye(3)
def key(M): return tuple(np.round(M,6).ravel())
def gen(gs,cap=200):
    G={key(np.eye(3))}; fr=[np.eye(3)]
    while fr:
        nf=[]
        for A in fr:
            for g in gs:
                B=g@A; k=key(B)
                if k not in G:
                    G.add(k); nf.append(B)
                    if len(G)>cap: return None
        fr=nf
    return len(G)
H1=[R(np.array([1.,0,0])),R(np.array([0,1.,0]))]
res={}
for i,a in enumerate(D):
    for b in D[i+1:]:
        if abs(a@b)>1e-9: continue
        w=np.cross(a,b)
        ok = any(np.allclose(w,d) or np.allclose(w,-d) for d in D) or np.min(np.abs(w))<1e-9
        if not ok: continue
        # exclude H1 ∩ H2 ≠ 1 (an H2 axis equal to an H1 axis)
        if any(np.max(np.abs(np.abs(x)-e))<1e-9 for x in (a,b,w) for e in np.eye(3)): continue
        n=gen(H1+[R(a),R(b)])
        res[n]=res.get(n,0)+1
print("frames by |<H1,H2>| (None = >200, i.e. infinite or large):",res)
