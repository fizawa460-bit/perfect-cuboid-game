import pickle,itertools,os,sys,importlib.util
spec=importlib.util.spec_from_file_location('pb','padic_bq.py'); pb=importlib.util.module_from_spec(spec); spec.loader.exec_module(pb)
d=pickle.load(open(sys.argv[1],'rb')); MAXL=int(os.environ.get('MAXL','4')); l=int(os.environ.get('PRIME','2'))
for name,tg,k,n,O,smin in d:
    g=pb.build(O)
    words={'':pb.I3}; f=['']
    for L in range(MAXL):
        nf=[]
        for w in f:
            for c in 'abcxyz':
                if w and w[-1]==c: continue
                nw=w+c; words[nw]=pb.mm(words[w],g[c]); nf.append(nw)
        f=nf
    H=[]; seen=set()
    for w,M in words.items():
        if not w: continue
        t=pb.tlen(M,l)
        if t<=0: continue
        key=min(min(w[i:]+w[:i] for i in range(len(w))),min(w[::-1][i:]+w[::-1][:i] for i in range(len(w))))
        if key in seen: continue
        seen.add(key); H.append((w,M,t))
    def pw(M,k):
        R=pb.I3
        for _ in range(k): R=pb.mm(R,M)
        return R
    best=None
    MINR=float(os.environ.get('MINR','0')); PW=[int(x) for x in os.environ.get('POW','1,2,3').split(',')]
    H=[h for h in H if h[2]>=MINR*len(h[0])]; print('using',len(H),flush=True)
    for (a,A,ta),(b,B,tb) in itertools.combinations(H,2):
        for i in PW:
            for j in PW:
                L=i*len(a)+j*len(b)
                if best and L>=best[0]: continue
                Ai=pw(A,i); Bj=pw(B,j)
                x=pb.tlen(pb.mm(Ai,Bj),l); y=pb.tlen(pb.mm(Ai,pb.T(Bj)),l)
                if min(x,y)>abs(i*ta-j*tb): best=(L,(a,i),(b,j),i*ta,j*tb,x,y)
    print(name,tuple(round(x,4) for x in tg),'classes',len(H),'best',best,flush=True)
