import pickle,numpy as np
out=pickle.load(open('spot_out.pkl','rb'))
done=set()
for tt,ci,tri,M,O in out:
    key=(str(tt),tri)
    if key in done: continue
    done.add(key)
    D=np.abs(O[:,0,None]*O[None,:,1]-O[:,1,None]*O[None,:,0]); np.fill_diagonal(D,0)
    # clusters at scale 1e-3
    N=len(O); lab=list(range(N))
    for i in range(N):
        for j in range(N):
            if D[i,j]<1e-3:
                a,b=lab[i],lab[j]
                if a!=b: lab=[a if x==b else x for x in lab]
    from collections import Counter
    c=Counter(lab)
    print(tri,'cluster sizes(>1):',sorted([v for v in c.values() if v>1],reverse=True))
    if len(done)>8: break
