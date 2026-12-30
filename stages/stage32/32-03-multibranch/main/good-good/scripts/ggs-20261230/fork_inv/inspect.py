import sys
src=open('run4.py').read()
exec(src.split("res=pickle.load(open(sys.argv[1]")[0])
import pickle
res=pickle.load(open('covers4_final.pkl','rb'))
tt=((1,1,1,1),(2,1,1),(1,1,1,1),(2,2),(2,1,1),(2,2))
for ci,(Pc,Qc) in enumerate(res[tt]):
    S=simple_pts(Pc,Qc); print('cover',ci,'simple',len(S))
    cnt=0
    for tri in itertools.combinations(range(12),3):
        src_=np.array([hom(S[i][1]) for i in tri]); tgt=np.array([hom(2+0j),hom(-2+0j),hom(INF)])
        lam=mobmap((src_[0][None],src_[1][None],src_[2][None]),(tgt[0][None],tgt[1][None],tgt[2][None]))[0]
        O=[];lab=[]
        for i in range(12):
            if i in tri: continue
            O+=q_pre(toc(lam@hom(S[i][1]))); lab+=[S[i][0]]*4
        O=np.array([hom(z) for z in O])
        f=search(O,4)
        out=[M for M in f if not inoct(M)]
        if out:
            cnt+=1
            if cnt<=3:
                for M in out[:2]:
                    h=hits(M[None],O,O)[0]
                    img=nrm((M@O.T).T); 
                    print(' tri',tri,'labels of tri',[S[i][0] for i in tri],'hits',h.sum(),'/',len(O),'M',np.round(normM(M),4).tolist())
    print(' legs with outside',cnt)
