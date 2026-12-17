# Check of the face form of Gauss-Bonnet (sub-shell12 identity (II)) on random triangulations of the sphere
# (arbitrary vertex degrees).  For a connected vertex set H:
#   sum_{v in H}(deg v - 6) = sum_{b-corners}(2 - s) - sum_{b with all nbrs in H} deg b + 6 f_H - 12,
# corners = maximal cyclic runs (length s) of H-neighbours of a vertex b not in H; f_H = number of components of
# S^2 minus K_H (K_H = H, H-H edges, triangles with 3 vertices in H) = faces of the H-graph not filled by H-triangles.
import random, itertools
def icosa():
    t=(1+5**.5)/2
    V=[(-1,t,0),(1,t,0),(-1,-t,0),(1,-t,0),(0,-1,t),(0,1,t),(0,-1,-t),(0,1,-t),(t,0,-1),(t,0,1),(-t,0,-1),(-t,0,1)]
    F=[(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),
       (3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
    return len(V),[tuple(f) for f in F]
def subdivide(n,F):
    mid={}; G=[]
    def m(a,b):
        nonlocal n
        k=(min(a,b),max(a,b))
        if k not in mid: mid[k]=n; n+=1
        return mid[k]
    for a,b,c in F:
        x,y,z=m(a,b),m(b,c),m(c,a); G+= [(a,x,z),(x,b,y),(z,y,c),(x,y,z)]
    return n,G
def orient_link(n,F):
    # cyclic neighbour order around each vertex from oriented faces
    nxt={v:{} for v in range(n)}
    for a,b,c in F:
        nxt[a][b]=c; nxt[b][c]=a; nxt[c][a]=b
    link={}
    for v in range(n):
        s=next(iter(nxt[v])); cyc=[s]; x=nxt[v][s]
        while x!=s: cyc.append(x); x=nxt[v][x]
        link[v]=cyc
    return link
def flip(F,rng):
    # random edge flip keeping the complex simplicial and orientation
    E={}
    for i,(a,b,c) in enumerate(F):
        for x,y in ((a,b),(b,c),(c,a)): E[(x,y)]=i
    i=rng.randrange(len(F)); a,b,c=F[i]; x,y,z=[(a,b,c),(b,c,a),(c,a,b)][rng.randrange(3)]
    j=E[(y,x)]; d=[w for w in F[j] if w not in (x,y)][0]
    if (z,d) in E or (d,z) in E: return
    deg={}
    for f in F:
        for w in f: deg[w]=deg.get(w,0)+1
    if deg[x]<=3 or deg[y]<=3: return
    F[i]=(z,x,d); F[j]=(d,y,z)
def check(n,F,H):
    link=orient_link(n,F); H=set(H)
    deg={v:len(link[v]) for v in range(n)}
    lhs=sum(deg[v]-6 for v in H)
    corners=0; surr=0
    for b in range(n):
        if b in H: continue
        L=[w in H for w in link[b]]
        if not any(L): continue
        if all(L): surr+=-deg[b]; continue
        k=L.index(False); L=L[k:]+L[:k]; s=0
        for x in L+[False]:
            if x: s+=1
            elif s: corners+=2-s; s=0
    # faces: components of non-H-triangles glued along edges with a non-H endpoint
    T=[f for f in F if not all(w in H for w in f)]
    idx={}; 
    for i,f in enumerate(T):
        for x,y in ((f[0],f[1]),(f[1],f[2]),(f[2],f[0])):
            if not (x in H and y in H): idx.setdefault((min(x,y),max(x,y)),[]).append(i)
    par=list(range(len(T)))
    def fd(i):
        while par[i]!=i: par[i]=par[par[i]]; i=par[i]
        return i
    for e,l in idx.items():
        for i in l[1:]: par[fd(i)]=fd(l[0])
    f_H=len({fd(i) for i in range(len(T))})
    return lhs, corners+surr+6*f_H-12, f_H
rng=random.Random(7); bad=0; tested=0; fmax=0
for trial in range(300):
    n,F=icosa(); n,F=subdivide(n,F); n,F=subdivide(n,F)
    for _ in range(rng.randrange(50,600)): flip(F,rng)
    link=orient_link(n,F)
    for _ in range(10):
        H={rng.randrange(n)}; target=rng.randrange(1,n-5); p=rng.random()*0.8+0.2
        frontier=list(H)
        while len(H)<target and frontier:
            v=rng.choice(frontier)
            cand=[w for w in link[v] if w not in H]
            if not cand: frontier.remove(v); continue
            w=rng.choice(cand)
            if rng.random()<p: H.add(w); frontier.append(w)
            else: frontier.remove(v) if rng.random()<0.1 else None
        a,b,f=check(n,F,H); tested+=1; fmax=max(fmax,f)
        if a!=b: bad+=1
print("identity (II) on random sphere triangulations: tested %d sets, violations %d, max f_H = %d"%(tested,bad,fmax))
