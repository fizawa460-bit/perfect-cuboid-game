import sys,time; sys.argv=['x','5','1']
src=open('covers.py').read().split('out={}\nt0=time.time()')[0]
exec(src)
tt=sorted(reps,key=lambda k:hur[k])[2]
A,Bb,M,Mi,rest=setup(tt); print(tt,A,Bb,rest)
found=[]
for rep in range(3):
    Xs=newton_batch(rest,2000); t=time.time(); nv=0
    seen=set()
    for X in Xs:
        abk=tuple(np.round(X[:6],6))
        if abk in seen: continue
        seen.add(abk)
        r=analyse(X,tt,A,Bb,M,Mi)
        if r is None: continue
        nv+=1
        kv=key_of(r[3],r[4])
        if any(abs(kv-f)<1e-7*(1+abs(kv)) for f in found): continue
        found.append(kv)
    print(rep,len(Xs),nv,len(found),round(time.time()-t,1),flush=True)
print(sorted(found,key=abs)[:10])
