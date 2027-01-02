import sys,time; m=5; sys.argv=['x','5','1']
src=open('covers.py').read().split('out={}\nt0=time.time()')[0]
exec(src)
exec(open('covers.py').read().split('out={}\nt0=time.time()')[1].split('for k in sorted(reps')[0])
d=pickle.load(open('covers5.pkl','rb'))['covers']
tt=sorted(d,key=lambda k:hur[k])[0]; lst=d[tt]
keys=[]
for P,Q,_ in lst:
    r=analysePQ(P,Q,tt); keys.append(key_of(r[3],r[4]))
keys=np.array(keys); print(tt,np.round(keys,4))
br=[i for i in range(6) if ind[tt[i]]>0]
norms=[setupAB(tt,A,B2) for A in br for B2 in br if A!=B2]
newk=[]
for b in range(24):
    A,Bb,M,Mi,rest=norms[b%len(norms)]
    for X in newton_batch(rest,2000):
        r=analyse(X,tt,A,Bb,M,Mi)
        if r is None: continue
        kv=key_of(r[3],r[4])
        if np.min(np.abs(keys-kv)/(1+abs(kv)))>1e-6:
            if not any(abs(kv-k2)<1e-6*(1+abs(kv)) for k2,_ in newk):
                newk.append((kv,r)); print('NEW',b,(A,Bb),np.round(kv,6),'nearest',np.round(keys[np.argmin(np.abs(keys-kv))],6),flush=True)
                P,Q=r[0],r[1]
                W=np.polysub(np.polymul(np.polyder(P),Q),np.polymul(P,np.polyder(Q)))
                print('  crit',np.round(np.roots(np.trim_zeros(W,'f')),6)); print('  simple',np.round(r[2],6))
print('total new',len(newk))
pickle.dump([(k,r[0],r[1],r[2]) for k,r in newk],open('new5.pkl','wb'))
