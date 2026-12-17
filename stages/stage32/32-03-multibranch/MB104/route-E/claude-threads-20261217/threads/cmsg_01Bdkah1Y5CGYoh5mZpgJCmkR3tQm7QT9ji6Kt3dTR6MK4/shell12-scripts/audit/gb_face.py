import random,sys
sys.path.insert(0,'/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4/shell12-scripts/audit')
from tri import *
def comps(R,S):
    S=set(S); out=[]; seen=set()
    for s in S:
        if s in seen: continue
        st=[s]; c={s}; seen.add(s)
        while st:
            v=st.pop()
            for w in R[v]:
                if w in S and w not in seen: seen.add(w); c.add(w); st.append(w)
        out.append(c)
    return out
def corners(R,b,H):
    L=[w in H for w in R[b]]
    if all(L): return None
    k=L.index(False); L=L[k:]+L[:k]; out=[]; s=0
    for x in L+[False]:
        if x: s+=1
        elif s: out.append(s); s=0
    return out
def faces_nontri(R,F,H):
    # faces of G_H via rotation system; a face of length 3 is an H-triangle iff it is a triangle of F
    if len(H)==1: return 1, [None]
    fs=subgraph_faces(R,H)
    Ts={frozenset(t) for t in F if all(w in H for w in t)}
    tris=set(tuple(sorted(t)) for t in F)
    out=[]
    for f in fs:
        if len(f)==3:
            vs=[e[0] for e in f]
            # check orientation-consistent triangle of F
            a,b,c=vs
            if (a,b,c) in Fset or (b,c,a) in Fset or (c,a,b) in Fset: continue
        out.append(f)
    return len(out), out
SIDE=0
rng=random.Random(12345); bad=0; tests=0; maxf=0; badleaf=0; leaves=0
for trial in range(400):
    N=rng.randrange(8,120); n,F=random_tri(rng,N); R=rot(n,F)
    Fset=set(F)
    for _ in range(10):
        # random connected H by BFS-ish growth, or random set's component
        if rng.random()<0.5:
            S={v for v in range(n) if rng.random()<rng.random()}
            cs=comps(R,S)
            if not cs: continue
            H=rng.choice(cs)
        else:
            H={rng.randrange(n)}; tgt=rng.randrange(1,n)
            while len(H)<tgt:
                v=rng.choice(list(H)); w=rng.choice(R[v])
                if w not in H: H.add(w)
                elif rng.random()<0.02: break
        if len(H)==n: continue
        y2=sum(R[v].__len__()-6 for v in H)  # = -sum(6-deg) ; in {4,8}: 2y
        cs_=0; sur=0
        for b in range(n):
            if b in H: continue
            c=corners(R,b,H)
            if c is None: sur+=len(R[b]); continue
            cs_+=sum(2-s for s in c)
        fH,fl=faces_nontri(R,F,H); maxf=max(maxf,fH)
        rhs=cs_-sur+6*fH-12; tests+=1
        if y2!=rhs: bad+=1; print("VIOL",n,len(H),y2,rhs)
        # leaf check: each nontri face F0 of G_H: e_F (boundary walk length) == sum over b strictly inside F0 of sum(s-1)
        if len(H)>1:
            # identify vertices inside each face: flood from each non-H vertex over non-H vertices; component touches face via triangles
            # map non-H component -> face: pick a triangle (b,x,y) with x,y in H consecutive -> dart (x,y) or (y,x) on the face
            dart2face={}
            for i,f in enumerate(fl):
                for e in f: dart2face[e]=i
            nonH=comps(R,set(range(n))-H)
            acc={i:0 for i in range(len(fl))}
            for C in nonH:
                fids=set(); tot=0
                for b in C:
                    c=corners(R,b,H)
                    if c: tot+=sum(s-1 for s in c)
                    elif c is None: tot+=len(R[b])
                    # find face via triangle b,x,y with x,y in H
                    for (a1,b1,c1) in F:
                        tri=(a1,b1,c1)
                        if b in tri:
                            k=tri.index(b); x,y=tri[(k+1)%3],tri[(k+2)%3]
                            if x in H and y in H: fids.add(dart2face[(x,y)] if SIDE==0 else dart2face[(y,x)])
                if len(fids)>1: print("component in two faces?!")
                if fids: acc[fids.pop()]+=tot
            for i,f in enumerate(fl):
                leaves+=1
                if acc[i]!=len(f): badleaf+=1
print("GB face form: tests",tests,"violations",bad,"max f_H",maxf)
print("e_F = sum_corners(s-1) per face: faces",leaves,"violations",badleaf)
