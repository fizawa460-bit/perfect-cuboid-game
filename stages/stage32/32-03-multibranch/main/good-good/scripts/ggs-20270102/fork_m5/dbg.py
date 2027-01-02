import sys; sys.argv=['x','3','1']
src=open('covers.py').read().split('out={}\nt0=time.time()')[0]
exec(src)
tt=sorted(reps,key=lambda k:hur[k])[0]
A,Bb,M,Mi,rest=setup(tt)
print(tt,A,Bb,rest)
Xs=newton_batch(rest,2000)
print('converged',len(Xs))
for X in Xs[:5]:
    print(X)
    na=m-2; a=X[:na]; b=X[na:2*na]
    GA=np.concatenate([[0,0,1],a])[::-1]; GB=np.concatenate([[1],b,[0,0]])[::-1]
    P=Mi[0,0]*GA+Mi[0,1]*GB; Q=Mi[1,0]*GA+Mi[1,1]*GB
    for c in range(6): print(c,roots_mult(polyH(*Bh[c],P,Q)))
