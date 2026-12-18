import random, itertools, sys, functools
def gen(t,rng):
    H=4*t+2
    sigma=[0]*H; vert=[0]*H; pos=[0]*H
    for v in range(t):
        for i in range(4):
            h=4*v+i; sigma[h]=4*v+(i+1)%4; vert[h]=v; pos[h]=i%2
    L1,L2=4*t,4*t+1
    sigma[L1]=L1; sigma[L2]=L2; vert[L1]=t; vert[L2]=t+1
    hs=list(range(H)); rng.shuffle(hs)
    alpha=[0]*H
    for i in range(0,H,2): alpha[hs[i]]=hs[i+1]; alpha[hs[i+1]]=hs[i]
    if alpha[L1]==L2: return None
    # connected
    V=t+2; par=list(range(V))
    def f(x):
        while par[x]!=x: x=par[x]
        return x
    for h in range(H): par[f(vert[h])]=f(vert[alpha[h]])
    if len({f(v) for v in range(V)})>1: return None
    # faces
    phi=[sigma[alpha[h]] for h in range(H)]
    seen=[-1]*H; faces=[]
    for h in range(H):
        if seen[h]<0:
            c=[];x=h
            while seen[x]<0: seen[x]=len(faces); c.append(x); x=phi[x]
            faces.append(c)
    E=H//2; F=len(faces)
    if V-E+F!=2: return None
    return dict(t=t,H=H,alpha=alpha,vert=vert,pos=pos,faces=faces,face_of=seen,L1=L1,L2=L2)
def counts(G,Ls):
    t=G['t'];H=G['H'];alpha=G['alpha'];vert=G['vert'];pos=G['pos'];faces=G['faces'];fo=G['face_of']
    L1,L2=G['L1'],G['L2']
    edges=[(h,alpha[h]) for h in range(H) if h<alpha[h]]
    F=len(faces)
    nF=[0]*F; nF[fo[L1]]+=1; nF[fo[L2]]+=1
    # side multiplicity of edge in faces
    inc=[]
    for (h,g) in edges: inc.append((fo[h],fo[g]))
    def enum(target, parity):
        # parity: list per edge 0/1 ; count k>=1 with k%2==parity, face sums==target
        @functools.lru_cache(None)
        def rec(i,rem):
            if i==len(edges): return 1 if all(r==0 for r in rem) else 0
            a,b=inc[i]; tot=0; k=2-parity[i] if parity[i]==0 else 1
            while True:
                r=list(rem); r[a]-=k; r[b]-=k
                if min(r)<0: break
                tot+=rec(i+1,tuple(r)); k+=2
            return tot
        return rec(0,tuple(target))
    A=D=0
    tA=[2*L for L in Ls]; tD=[2*Ls[i]+nF[i] for i in range(F)]
    for bits in itertools.product((0,1),repeat=t):
        c=list(bits)+[0,1]
        parA=tuple((c[vert[h]]+c[vert[g]])%2 for (h,g) in edges)
        A+=enum(tuple(tA),parA)
        def col(h): return pos[h]+c[vert[h]] if h<4*t else (0 if h==L1 else 1)
        parD=tuple((1+col(h)+col(g))%2 for (h,g) in edges)
        D+=enum(tuple(tD),parD)
    return A,D
rng=random.Random(int(sys.argv[1])); T=int(sys.argv[2])
bad=0;tested=0;same=0
while tested<int(sys.argv[3]):
    G=gen(T,rng)
    if G is None: continue
    sf = G['face_of'][G['L1']]==G['face_of'][G['L2']]
    tested+=1; same+=sf
    F=len(G['faces'])
    for _ in range(15):
        Ls=[rng.randint(1,2*T+2) for _ in range(F)]
        A,D=counts(G,Ls)
        if A>D:
            bad+=1; print("FAIL same" if sf else "FAIL diff",Ls,A,D)
print("tested",tested,"same",same,"bad",bad)
