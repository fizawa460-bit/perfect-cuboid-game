import pickle, sys, numpy as np, collections
res=[]
for f in sys.argv[1:]: res+=pickle.load(open(f,'rb'))
by=collections.defaultdict(list)
for r in res: by[r[0]].append(r)
for fn,L in sorted(by.items()):
    reps=[]; bad=0; cm=0; fail=0
    for r in L:
        if r[2] is None: bad+=1; continue
        v=np.concatenate([r[2],r[3]])
        same=False
        for u in reps:
            if np.all(np.abs(v-u)<=1e-6*(1+np.abs(u))): same=True; break
        if not same:
            reps.append(v)
            if not r[4]['ok']: fail+=1
            elif r[4]['comp_CM']: cm+=1
    print(fn,'distinct',len(reps),'refine_bad',bad,'comp_CM',cm,'fail',fail)
