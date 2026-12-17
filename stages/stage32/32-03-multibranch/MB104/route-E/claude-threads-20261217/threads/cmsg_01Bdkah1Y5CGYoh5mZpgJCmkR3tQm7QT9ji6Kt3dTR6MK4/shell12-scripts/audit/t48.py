exec(open('/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4/shell12-scripts/audit/gb_face.py').read().split("rng=random.Random(12345)")[0])
import pickle, glob, random
from fractions import Fraction as Fr
T=[]
for g in glob.glob('/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4/shell12-scripts/audit/f48_*.pkl'): T+=pickle.load(open(g,'rb'))
rng=random.Random(3); tests=0; bad=[0]*4; nosur=0
for n,F in T:
    R=rot(n,F); Fset=set(F)
    assert all(len(R[v]) in (4,8) for v in range(n))
    for _ in range(400):
        p=rng.random()
        Om={v for v in range(n) if rng.random()<p}
        if not Om or len(Om)==n: continue
        y=sum(1 if len(R[v])==8 else -1 for v in Om)
        Hs=comps(R,Om); Is=comps(R,set(range(n))-Om)
        cid={v:i for i,H in enumerate(Hs) for v in H}
        adj=[set(cid[w] for b in I for w in R[b] if w in Om) for I in Is]
        f=[]
        for H in Hs:
            if len(H)==1: f.append(1); continue
            nt=0
            for fc in subgraph_faces(R,H):
                if len(fc)==3:
                    a,b_,c=[e[0] for e in fc]
                    if (a,b_,c) in Fset or (b_,c,a) in Fset or (c,a,b_) in Fset: continue
                nt+=1
            f.append(nt)
        w=Fr(0); sur=0; wleaf=Fr(0)
        isl={b:j for j,I in enumerate(Is) for b in I}
        perI=[Fr(0)]*len(Is); eF=[0]*len(Is); corI=[Fr(0)]*len(Is)
        for b in range(n):
            if b in Om: continue
            c=corners(R,b,Om)
            if c is None: sur+=len(R[b]); continue
            perI[isl[b]]+=sum(Fr(2-s,2) for s in c); eF[isl[b]]+=sum(s-1 for s in c); corI[isl[b]]+=Fr(len(c),2)
        W=sum(perI)
        tests+=1
        # exact identity
        bad[0]+= Fr(y)!=W-Fr(sur,2)+3*sum(x-2 for x in f)
        M=len(Is)
        bad[1]+= sum(x-2 for x in f)!=M-1-len(Hs)
        if sur==0:
            nosur+=1
            L=[j for j,a in enumerate(adj) if len(a)==1]
            bound=sum(perI[j] for j in range(M) if j not in L)+sum(corI[j]+max(Fr(0),3-Fr(eF[j],2)) for j in L)-6
            bad[2]+= y>bound
            bad[3]+= y> W+3*(len(L)-2)
print("{4,8} triangulations:",len(T),"Omega sets",tests,"(no surrounded:",nosur,") fails: identity",bad[0],"tree",bad[1],"leaf-redistributed bound",bad[2],"L_r bound",bad[3])
