exec(open('gap.py').read().split("m=int(sys.argv[1])")[0])
import pickle
for m,fn in ((2,'../fork_v4v4/inv_m2_s4.pkl'),(3,'../fork_v4v4/inv_m3_s4.pkl')):
    L=legs(m); res=pickle.load(open(fn,'rb'))
    stats=collections.Counter()
    for idx,desc,found in res:
        _,O,lab=L[idx]
        for M in found:
            ov=overlap(M,O)
            # map f-values: lab[i] = f(O[i]) ; find permutation
            im=(M@O.T).T; im/=np.linalg.norm(im,axis=1,keepdims=True)
            dd=np.abs(im[:,0,None]*O[None,:,1]-im[:,1,None]*O[None,:,0])
            j=dd.argmin(axis=1)
            pairs=set((lab[i],lab[j[i]]) for i in range(len(O)) if dd[i,j[i]]<TOL)
            # is it a function a->sigma(a)?
            d={};ok=True
            for a,c in pairs:
                if a in d and d[a]!=c: ok=False
                d[a]=c
            stats[(ov==len(O),ok,len(d))]+=1
    print(m,dict(stats), 'lab sample',lab[:6])
