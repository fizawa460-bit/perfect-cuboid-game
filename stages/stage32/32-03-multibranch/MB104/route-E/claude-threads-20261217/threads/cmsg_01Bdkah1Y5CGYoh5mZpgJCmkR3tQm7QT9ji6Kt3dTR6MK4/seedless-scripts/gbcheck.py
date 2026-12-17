# Random sphere triangulations (multi-edges allowed, no loops), random connected H.
# Checks: D' = faces touching H; fans at non-H vertices (j>=2); unpinched boundary circles;
# Gauss-Bonnet: sum_int(6-deg)+sum_fans(3-j) = 6(2-k); per circle m=sum(j-2): m!=1, m==0 => |H|==1.
import random, sys
class Mesh:
    def __init__(s):
        # octahedron
        s.org=[];s.nxt=[];s.tw=[];s.fc=[];s.nf=0;s.nv=6
        F=[(0,1,2),(0,2,3),(0,3,4),(0,4,1),(5,2,1),(5,3,2),(5,4,3),(5,1,4)]
        emap={}
        for f in F: s.addface(f,emap)
        for (a,b),h in emap.items(): s.tw[h]=emap[(b,a)]
    def addface(s,f,emap=None):
        base=len(s.org); fid=s.nf; s.nf+=1
        for i in range(3):
            s.org.append(f[i]); s.nxt.append(base+(i+1)%3); s.tw.append(None); s.fc.append(fid)
            if emap is not None: emap[(f[i],f[(i+1)%3])]=base+i
        return base
    def dst(s,h): return s.org[s.nxt[h]]
    def faces(s):
        seen={};
        for h in range(len(s.org)): seen.setdefault(s.fc[h],h)
        return seen
    def outhe(s):
        o={}
        for h in range(len(s.org)): o.setdefault(s.org[h],[]).append(h)
        return o
    def deg(s,v,out): return len(out[v])
    def split(s,h):  # insert vertex in face of h
        a=s.org[h]; h1=s.nxt[h]; b=s.org[h1]; h2=s.nxt[h1]; c=s.org[h2]
        v=s.nv; s.nv+=1; f=s.fc[h]
        # reuse face f for (a,b,v)
        # new halfedges
        n=len(s.org)
        # face f: h (a->b), x0 (b->v), x1 (v->a)
        # face g: h1 (b->c), y0 (c->v), y1 (v->b)
        # face k: h2 (c->a), z0 (a->v), z1 (v->c)
        g=s.nf; k=s.nf+1; s.nf+=2
        for (o,fc) in [(b,f),(v,f),(c,g),(v,g),(a,k),(v,k)]:
            s.org.append(o); s.nxt.append(None); s.tw.append(None); s.fc.append(fc)
        x0,x1,y0,y1,z0,z1=range(n,n+6)
        s.nxt[h]=x0; s.nxt[x0]=x1; s.nxt[x1]=h
        s.nxt[h1]=y0; s.nxt[y0]=y1; s.nxt[y1]=h1; s.fc[h1]=g
        s.nxt[h2]=z0; s.nxt[z0]=z1; s.nxt[z1]=h2; s.fc[h2]=k
        s.tw[x0]=y1; s.tw[y1]=x0; s.tw[y0]=z1; s.tw[z1]=y0; s.tw[z0]=x1; s.tw[x1]=z0
    def flip(s,h,out):
        t=s.tw[h]
        a=s.org[h]; b=s.org[t]
        h1=s.nxt[h]; h2=s.nxt[h1]; c=s.org[h2]
        t1=s.nxt[t]; t2=s.nxt[t1]; d=s.org[t2]
        if c==d: return False   # would create loop
        if len(out[a])<=3 or len(out[b])<=3: return False
        # new edge c-d: h: d->c in face (d,c,a)?; standard flip
        f=s.fc[h]; g=s.fc[t]
        # face f: h (d->c), h2 (c->a), t1 (a->d)
        # face g: t (c->d), t2 (d->b), h1 (b->c)
        s.org[h]=d; s.org[t]=c
        s.nxt[h]=h2; s.nxt[h2]=t1; s.nxt[t1]=h; s.fc[t1]=f; s.fc[h2]=f; s.fc[h]=f
        s.nxt[t]=t2; s.nxt[t2]=h1; s.nxt[h1]=t; s.fc[h1]=g; s.fc[t2]=g; s.fc[t]=g
        out[a].remove(h); out[b].remove(t); out[d].append(h); out[c].append(t)
        return True

def check(seed):
    rnd=random.Random(seed); M=Mesh()
    for _ in range(rnd.randint(5,60)):
        M.split(rnd.randrange(len(M.org)))
    out=M.outhe()
    for _ in range(rnd.randint(0,400)):
        M.flip(rnd.randrange(len(M.org)),out)
    out=M.outhe()
    # sanity: no loops
    for h in range(len(M.org)): assert M.org[h]!=M.dst(h)
    V=M.nv; E=len(M.org)//2; F=M.nf; assert V-E+F==2
    nb={v:[M.dst(h) for h in out[v]] for v in range(V)}
    res=[]
    for trial in range(6):
        s0=rnd.randrange(V); H={s0}; target=rnd.randint(1,max(1,V-2))
        fr=[s0]
        while fr and len(H)<target:
            x=rnd.choice(fr); cand=[y for y in nb[x] if y not in H]
            if not cand: fr.remove(x); continue
            y=rnd.choice(cand); H.add(y); fr.append(y)
        if len(H)==V: continue
        Dp={M.fc[h] for h in range(len(M.org)) if M.org[h] in H}
        # vertices of D'
        VD={M.org[h] for h in range(len(M.org)) if M.fc[h] in Dp}
        for v in VD-H: assert any(u in H for u in nb[v])
        # boundary half-edges
        bnd=[h for h in range(len(M.org)) if M.fc[h] in Dp and M.fc[M.tw[h]] not in Dp]
        nextb={}; fanj={}
        for h in bnd:
            y=M.dst(h); assert y not in H
            j=1; hp=M.nxt[h]
            while M.fc[M.tw[hp]] in Dp:
                hp=M.nxt[M.tw[hp]]; j+=1
            nextb[h]=hp; fanj[h]=j
            assert j>=2
        seen=set(); circles=[]
        for h in bnd:
            if h in seen: continue
            cyc=[]; x=h
            while x not in seen:
                seen.add(x); cyc.append(x); x=nextb[x]
            assert x==h
            circles.append(cyc)
        k=len(circles)
        fanverts={M.dst(h) for h in bnd}
        interior=[v for v in VD if v not in fanverts]
        lhs=sum(6-len(out[v]) for v in interior)+sum(3-fanj[h] for h in bnd)
        # D' connected? (H connected) -> chi = 2-k
        assert lhs==6*(2-k),(lhs,k)
        for cyc in circles:
            L=len(cyc); m=sum(fanj[h]-2 for h in cyc)
            assert m!=1
            if m==0: assert len(H)==1
            if L==2: res.append(('bigon',[fanj[h] for h in cyc]))
        res.append(('ok',len(H),k))
    return res
tot=0; big=0; kmax=0; bigons=0
for sd in range(int(sys.argv[1]) if len(sys.argv)>1 else 3000):
    for r in check(sd):
        if r[0]=='ok': tot+=1; kmax=max(kmax,r[2])
        else: bigons+=1
print("cases",tot,"max k",kmax,"bigon circles seen",bigons)
