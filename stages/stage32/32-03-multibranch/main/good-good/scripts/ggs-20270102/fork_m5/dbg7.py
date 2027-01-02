import sys,time; sys.argv=['x','5','1']
src=open('covers.py').read().split('out={}\nt0=time.time()')[0]
exec(src)
tt=sorted(reps,key=lambda k:hur[k])[2]
A,Bb,M,Mi,rest=setup(tt)
found=[]; abset={}
sg=np.array([(-1)**(j+1) for j in range(3)]*2)
t0=time.time(); rep=0; bad=0
while time.time()-t0<95:
    Xs=newton_batch(rest,2000); rep+=1
    for X in Xs:
        ab=X[:6]
        k1=tuple(np.round(ab,5)); k2=tuple(np.round(ab*sg,5))
        if k1 in abset or k2 in abset: continue
        r=analyse(X,tt,A,Bb,M,Mi)
        if r is None: continue
        kv=key_of(r[3],r[4])
        # invariance check
        X2=X.copy(); X2[:6]=ab*sg
        r2=analyse(X2,tt,A,Bb,M,Mi)
        kv2=key_of(r2[3],r2[4]) if r2 else None
        if kv2 is None or abs(kv-kv2)>1e-6*(1+abs(kv)): bad+=1
        abset[k1]=kv
        if not any(abs(kv-f)<1e-7*(1+abs(kv)) for f in found): found.append(kv)
    if rep%5==0: print(rep,len(abset),len(found),'keybad',bad,flush=True)
