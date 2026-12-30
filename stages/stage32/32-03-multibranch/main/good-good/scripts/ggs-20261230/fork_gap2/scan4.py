import numpy as np, pickle, itertools, cmath, sys, collections, random
exec(open('scan.py').read().split("if __name__=='__main__':")[0])
src=open('../fork_inv/run4.py').read()
exec(src.split("res=pickle.load")[0].split("exec(open('invsearch.py').read())")[1])
res=pickle.load(open('../fork_inv/covers4_final.pkl','rb'))
allc=[(tt,ci,Pc,Qc) for tt,lst in res.items() for ci,(Pc,Qc) in enumerate(lst)]
nsample=int(sys.argv[1]); seed=int(sys.argv[2]) if len(sys.argv)>2 else 0
random.seed(seed)
hist=collections.Counter(); done=0
picks=[]
for (tt,ci,Pc,Qc) in allc:
    S=simple_pts(Pc,Qc)
    if len(S)!=12: continue
    for tri in itertools.combinations(range(12),3): picks.append((tt,ci,tri,S))
random.shuffle(picks)
for tt,ci,tri,S in picks[:nsample]:
    src_=[hom(S[i][1]) for i in tri]
    lam=mob_from3([src_[0],src_[1],src_[2]]); tgt=mob_from3([hom(2+0j),hom(-2+0j),hom(INF)])
    Lm=tgt@np.linalg.inv(lam)
    O=[]
    for i in range(12):
        if i in tri: continue
        p=toc(Lm@hom(S[i][1])); O+=q_pre(p)
    O=np.array([hom(z) for z in O]); assert len(O)==36
    b,_=scan(O); hist[b]+=1; done+=1
print('m 4 n 16 |O| 36 sampled legs',done,'of',len(picks),'max overlap outside oct, hist:',sorted(hist.items()),'overall max',max(hist))
