# Independent check: build actual pulled-back octahedral triangulations (branched covers, ramification<=2 at
# octahedron vertices only), random bad sets, random classes per component, and count places for S16
# per the C'-rules (vertex if good, edge if >=1 good end, face if >=1 good corner). Compare with sum B(v).
import itertools, random
from fractions import Fraction as Fr
# rotation group as signed permutation matrices, represented as maps on vertex set
V6=[(i,s) for i in range(3) for s in (1,-1)]
def rots():
    out=[]
    for p in itertools.permutations(range(3)):
        for sg in itertools.product((1,-1),repeat=3):
            # matrix M[i][p[i]]=sg[i]; acts on e_j: column j -> row i with p[i]=j
            sgnp=1
            for i in range(3):
                for j in range(i+1,3):
                    if p[i]>p[j]: sgnp=-sgnp
            if sgnp*sg[0]*sg[1]*sg[2]!=1: continue
            img={}
            for i in range(3):
                j=p[i]
                for s in (1,-1): img[(j,s)]=(i,s*sg[i])
            out.append(img)
    return out
G=rots(); assert len(G)==24
key=lambda g: tuple(g[v] for v in V6)
ID=[g for g in G if all(g[v]==v for v in V6)][0]
def comp(a,b): return {v:a[b[v]] for v in V6}
def inv(a): return {a[v]:v for v in V6}
def axisperm(g): return tuple(g[(j,1)][0] for j in range(3))  # where axis j goes
def typ(g):
    ap=axisperm(g); fx=[j for j in range(3) if ap[j]==j]
    return 'id' if len(fx)==3 else ('t%d'%fx[0] if len(fx)==1 else 'c')
S16=[g for g in G if typ(g)!='c']; assert len(S16)==16
faces=[tuple((i,s[i]) for i in range(3)) for s in itertools.product((1,-1),repeat=3)]
def fixes_edge(r,x,y): return {r[x],r[y]}=={x,y} and key(r)!=key(ID)
def fixes_face(r,f): return set(r[v] for v in f)==set(f) and key(r)!=key(ID)
# build covers from monodromy: dual graph = cube on 8 faces; faces adjacent if differ in one sign
fidx={f:k for k,f in enumerate(faces)}
dedges=[(f,g) for f,g in itertools.combinations(faces,2) if sum(a!=b for a,b in zip(f,g))==1]
def build(n,perm):  # perm[(f,g)] : sheet i of f glued to sheet perm[i] of g across shared edge
    # vertices: for octa vertex x, faces around x cyclically; corners (f,i) identified via gluing
    parent={}
    def find(u):
        while parent.setdefault(u,u)!=u: u=parent[u]
        return u
    def union(u,v): parent[find(u)]=find(v)
    P={}
    for (f,g),p in perm.items():
        P[(f,g)]=p; P[(g,f)]=[p.index(i) for i in range(n)]
    for (f,g),p in perm.items():
        shared=[v for v in f if v in g]
        for i in range(n):
            for x in shared: union((f,i,x),(g,p[i],x))
    corners=[(f,i,x) for f in faces for i in range(n) for x in f]
    vid={}; 
    for c in corners: vid.setdefault(find(c),len(vid))
    cv={c:vid[find(c)] for c in corners}
    lab={}; val={}
    for (f,i,x),v in cv.items(): lab[v]=x; val[v]=val.get(v,0)+1
    tris=[((f,i),[(cv[(f,i,x)],x) for x in f]) for f in faces for i in range(n)]
    # edges: (f,i) side opposite? edge with endpoints x,y in f shared with neighbour g
    edges=set()
    for (f,g),p in perm.items():
        x,y=[v for v in f if v in g]
        for i in range(n):
            edges.add((frozenset([(f,i),(g,p[i])]), cv[(f,i,x)],cv[(f,i,y)],x,y))
    # connectivity check
    return lab,val,tris,list(edges)
def connected(n,perm):
    adj={}
    for (f,g),p in perm.items():
        for i in range(n): adj.setdefault((f,i),[]).append((g,p[i])); adj.setdefault((g,p[i]),[]).append((f,i))
    st=[(faces[0],0)]; seen={st[0]}
    while st:
        u=st.pop()
        for w in adj[u]:
            if w not in seen: seen.add(w); st.append(w)
    return len(seen)==8*n
random.seed(1); NS=(3,4,5,6,7,8)
found=[]
def score(n,perm):
    if not connected(n,perm): return 10**6
    lab,val,tris,edges=build(n,perm)
    return sum(0 if v in (4,8) else 1 for v in val.values())+abs(sum(1 for v in val.values() if v==8)-(2*n-2))
for n in NS:
    got=0; att=0
    while got<4 and att<60:
        att+=1
        perm={e:random.sample(range(n),n) for e in dedges}; sc=score(n,perm)
        for it in range(4000):
            if sc==0: break
            e=random.choice(dedges); old=perm[e]; p=old[:]; i,j=random.sample(range(n),2); p[i],p[j]=p[j],p[i]; perm[e]=p
            s2=score(n,perm)
            if s2<=sc: sc=s2
            else: perm[e]=old
        if sc==0:
            lab,val,tris,edges=build(n,perm)
            found.append((n,lab,val,tris,edges)); got+=1
    print("n",n,"covers found",got,"attempts",att)
