# Independent test of sub-shell12 face Gauss-Bonnet (as y = sum (deg-6)/2 over H) and sub-Mr tree identity on random sphere triangulations.
import random
def bipyramid(n):
    T=[]
    for i in range(n):
        a,b=i,(i+1)%n; T.append((a,b,n)); T.append((b,a,n+1))
    return T
def build(T):
    E={}
    for (a,b,c) in T: E[(a,b)]=c; E[(b,c)]=a; E[(c,a)]=b
    return E
def flip_random(T,steps,rng):
    E=build(T); V=set(x for t in T for x in t)
    nb={v:set() for v in V}
    for (a,b) in E: nb[a].add(b)
    for _ in range(steps):
        a,b=rng.choice(list(E.keys()))
        c=E[(a,b)]; d=E[(b,a)]
        if c==d or d in nb[c] or len(nb[a])<=3 or len(nb[b])<=3: continue
        for e in [(a,b),(b,c),(c,a),(b,a),(a,d),(d,b)]: del E[e]
        nb[a].discard(b); nb[b].discard(a)
        for (x,y,z) in [(a,d,c),(d,b,c)]:
            E[(x,y)]=z;E[(y,z)]=x;E[(z,x)]=y
        nb[c].add(d); nb[d].add(c)
    return E,nb
def rotation(E,v,nb):
    # ccw order of neighbors: face (v,x,y) means y follows x
    start=next(iter(nb[v])); order=[start]; x=start
    while True:
        y=E[(v,x)]; 
        if y==start: break
        order.append(y); x=y
    return order
def test(rng,n=20,steps=3000):
    T=bipyramid(n); E,nb=flip_random(T,steps,rng); V=list(nb)
    rot={v:rotation(E,v,nb) for v in V}
    # random connected H
    sz=rng.randint(1,len(V)-3); H={rng.choice(V)}
    while len(H)<sz:
        v=rng.choice(list(H)); H.add(rng.choice(list(nb[v])))
    lhs=sum(len(nb[v])-6 for v in H)
    corners=0; encl=0
    for b in V:
        if b in H: continue
        lab=[x in H for x in rot[b]]
        if not any(lab): continue
        if all(lab): encl+=len(nb[b]); continue
        k=lab.index(False); Lb=lab[k:]+lab[:k]; s=0
        for x in Lb+[False]:
            if x: s+=1
            elif s: corners+=2-s; s=0
    # faces of G_H via rotation restricted to H; face tracing: from dart (u,v) next dart is (v, w) with w = successor... 
    rH={v:[x for x in rot[v] if x in H] for v in H}
    darts=set((u,v) for u in H for v in rH[u]); seen=set(); faces=[]
    for d0 in darts:
        if d0 in seen: continue
        f=[]; d=d0
        while d not in seen:
            seen.add(d); f.append(d); u,v=d
            r=rH[v]; i=r.index(u); w=r[(i-1)%len(r)]; d=(v,w)
        faces.append(f)
    nf=len(faces) if darts else 1
    tri=sum(1 for f in faces if len(f)==3 and E.get(f[0])==f[1][1])
    # triangle face of triangulation with all vertices in H: check orientation both ways
    tri=0
    for f in faces:
        if len(f)==3:
            (a,b),(b2,c),(c2,a2)=f
            if E.get((a,b))==c or E.get((b,a))==c: 
                # it is a triangulation triangle; is the G_H face exactly that triangle (no interior)? a 3-face of G_H bounded by a
                # triangulation triangle with all vertices in H must be that triangle unless sphere is tiny
                if E.get((a,b))==c and E.get((b,c))==a: tri+=1
    fH=nf-tri
    rhs=corners-encl+6*fH-12
    return lhs==rhs, lhs, rhs, len(H), fH
rng=random.Random(7); bad=0; tot=0; agg={}
for it in range(3000):
    ok,l,r,h,f=test(rng,n=rng.randint(6,30))
    tot+=1; bad+= (not ok)
    if not ok and bad<4: print("FAIL",l,r,h,f)
print("face GB (y via (deg-6)/2): %d/%d failures"%(bad,tot))
