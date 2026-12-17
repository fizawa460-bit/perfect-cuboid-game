# independent auditor code: random sphere triangulations (simplicial), rotation systems, faces of subgraphs
import random
def tetra():
    return 4,[(0,1,2),(0,2,3),(0,3,1),(1,3,2)]
def insert(n,F,rng):
    i=rng.randrange(len(F)); a,b,c=F[i]; v=n
    F[i]=(a,b,v); F.append((b,c,v)); F.append((c,a,v)); return n+1
def edgemap(F):
    E={}
    for i,(a,b,c) in enumerate(F):
        for x,y in ((a,b),(b,c),(c,a)): E[(x,y)]=i
    return E
def flip(F,rng,E=None):
    E=edgemap(F)
    i=rng.randrange(len(F)); t=F[i]; k=rng.randrange(3)
    x,y,z=t[k],t[(k+1)%3],t[(k+2)%3]
    j=E[(y,x)]; u=F[j]; d=[w for w in u if w not in (x,y)][0]
    if d==z or (z,d) in E or (d,z) in E: return False
    deg={}
    for f in F:
        for w in f: deg[w]=deg.get(w,0)+1
    if deg[x]<=3 or deg[y]<=3: return False
    F[i]=(z,x,d); F[j]=(d,y,z); return True
def rot(n,F):
    nxt={v:{} for v in range(n)}
    for a,b,c in F:
        nxt[a][b]=c; nxt[b][c]=a; nxt[c][a]=b
    R={}
    for v in range(n):
        s=next(iter(nxt[v])); cyc=[s]; x=nxt[v][s]
        while x!=s: cyc.append(x); x=nxt[v][x]
        R[v]=cyc
    return R
def random_tri(rng,N):
    n,F=tetra()
    while n<N: n=insert(n,F,rng)
    for _ in range(rng.randrange(0,6*N)): flip(F,rng)
    return n,F
def subgraph_faces(R,S):
    # faces of the plane graph induced on vertex set S (connected comps allowed) using rotation system restricted to S.
    # returns list of faces as lists of directed edges. For a disconnected graph this gives faces per component (each comp separately embedded)
    Rs={v:[w for w in R[v] if w in S] for v in S}
    darts=[(v,w) for v in S for w in Rs[v]]
    seen=set(); faces=[]
    for d in darts:
        if d in seen: continue
        f=[]; e=d
        while e not in seen:
            seen.add(e); f.append(e); v,w=e
            # next dart: at w, the successor of v in rotation (face traversal)
            L=Rs[w]; i=L.index(v); e=(w,L[(i-1)%len(L)])
        faces.append(f)
    return faces
