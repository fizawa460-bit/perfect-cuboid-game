import sys,time; sys.argv=['x','5','1']
src=open('covers.py').read().split('out={}\nt0=time.time()')[0]
exec(src)
for tt in sorted(reps,key=lambda k:hur[k]):
    A,Bb,M,Mi,rest=setup(tt)
    t=time.time(); Xs=newton_batch(rest,2000)
    ok=0; uab=set()
    for X in Xs:
        abk=tuple(np.round(X[:6],6))
        if abk in uab: continue
        uab.add(abk)
        if analyse(X,tt,A,Bb,M,Mi) is not None: ok+=1
    print(tt,hur[tt],'conv',len(Xs),'uniq',len(uab),'valid',ok,round(time.time()-t,1),flush=True)
