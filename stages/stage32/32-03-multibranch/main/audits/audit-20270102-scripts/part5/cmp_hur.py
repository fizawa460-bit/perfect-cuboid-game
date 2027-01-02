import itertools, pickle, subprocess, sys
for m in (4,5,6):
    ref=pickle.load(open(f'/tmp/gg2/fork_gap624/hurcls_js{m}.pkl','rb'))
    W=pickle.load(open('/tmp/gg2/fork_gap624/hurdp.pkl','rb'))[m] if False else None
    cache={}; mism=0; tot=0; totw=0.0; n=0
    for js in itertools.product(range(4),repeat=6):
        if sum(js)!=2*m-2: continue
        key=tuple(sorted(js))
        if key not in cache:
            out=subprocess.run(['./hurm6',str(m)]+[str(j) for j in js],capture_output=True,text=True).stdout.split()
            cache[key]=(float(out[1]),int(out[2]))
        w,c=cache[key]
        if c==0: 
            if js in ref and ref[js]!=0: mism+=1
            continue
        n+=1; tot+=c; totw+=w
        if ref.get(js)!=c: mism+=1; print('MISMATCH',m,js,c,ref.get(js))
    extra=[js for js in ref if ref[js] and (len(js)!=6)]
    print('m',m,'nonzero ordered tuples',n,'classes',tot,'weighted',totw,'ref tuples',len(ref),'ref classes',sum(ref.values()),'mismatch',mism)
