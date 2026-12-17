exec(open('/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4/shell12-scripts/audit/gb_face.py').read().split("rng=random.Random(12345)")[0])
import random
rng=random.Random(777); tests=0; bad=[0]*5; maxH=0; leafchk=0
for trial in range(600):
    N=rng.randrange(8,150); n,F=random_tri(rng,N); R=rot(n,F); Fset=set(F)
    for _ in range(6):
        p=rng.random()*0.8+0.1
        Om={v for v in range(n) if rng.random()<p}
        if not Om or len(Om)==n: continue
        Hs=comps(R,Om); Is=comps(R,set(range(n))-Om)
        cid={v:i for i,H in enumerate(Hs) for v in H}
        # adjacency island-component
        adj=[set() for _ in Is]
        for j,I in enumerate(Is):
            for b in I:
                for w in R[b]:
                    if w in Om: adj[j].add(cid[w])
        f=[]; fall=[]
        for H in Hs:
            Fset_=Fset
            if len(H)==1: f.append(1); fall.append(1); continue
            fs=subgraph_faces(R,H); nt=0
            for fc in fs:
                if len(fc)==3:
                    a,b_,c=[e[0] for e in fc]
                    if (a,b_,c) in Fset or (b_,c,a) in Fset or (c,a,b_) in Fset: continue
                nt+=1
            f.append(nt); fall.append(len(fs))
        M=len(Is); nH=len(Hs); maxH=max(maxH,nH)
        # tree: nodes = nH + M + #Htriangles ; edges = sum deg islands + #Htri
        ntri=sum(fa-fn for fa,fn in zip(fall,f))
        edges=sum(len(a) for a in adj)+ntri; nodes=nH+M+ntri
        # connectivity of bipartite H-island graph
        par=list(range(nH+M))
        def fd(i):
            while par[i]!=i: par[i]=par[par[i]]; i=par[i]
            return i
        for j,a in enumerate(adj):
            for h in a: par[fd(nH+j)]=fd(h)
        conn=len({fd(i) for i in range(nH+M)})==1
        tests+=1
        bad[0]+= not (conn and edges==nodes-1)
        bad[1]+= sum(x-2 for x in f)!=M-1-nH
        bad[2]+= M-1-nH != sum(2-len(a) for a in adj)-2
        L=sum(1 for a in adj if len(a)==1)
        bad[3]+= 3*sum(x-2 for x in f) > 3*(L-2)
        # shell12 stated form
        v=sum(x-2 for x in f) > M-2-sum(1 for x in f if x==1); bad[4]+=v
        if v and any(x>=2 for x in f): print("shell12 form fails with some f>=2")
        if v and not (sum(x-2 for x in f)==M-1-sum(1 for x in f if x==1)): print("off by more than 1")
        # deg H == number of islands adjacent == f_H (non-tri faces)
        for h in range(nH):
            d=sum(1 for a in adj if h in a)
            if d!=f[h]: bad[0]+=0; leafchk+=1
print("tests",tests,"max #H",maxH,"fail: tree",bad[0],"identity",bad[1],"island form",bad[2],"L_r bound",bad[3],"shell12 stated form",bad[4],"degH!=f_H",leafchk)
