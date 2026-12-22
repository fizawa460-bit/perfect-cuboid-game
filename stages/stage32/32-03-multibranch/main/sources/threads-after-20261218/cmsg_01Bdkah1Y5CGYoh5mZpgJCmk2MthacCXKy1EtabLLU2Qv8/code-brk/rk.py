import fit,sys
NB=int(sys.argv[1]);W=int(sys.argv[2])
fit.NB=NB
fit.th=[0]*NB
for k in range(-20,21):
    if k*k<NB: fit.th[k*k]+=1
fit.th2=fit.smul(fit.th,fit.th)
fit.F4=[(fit.sig(n,1) if n%2 else 0) for n in range(NB)]
fit.E2=[1]+[(-24*fit.sig(n,1))%fit.P for n in range(1,NB)]
cols=[]
for w in range(0,W+1,2): cols+=fit.basis(w)
# incremental rank by rows
P=fit.P;n=len(cols)
basisrows=[];pivs=[]
for r in range(NB):
    v=[c[r] for c in cols]
    for (pc,row) in zip(pivs,basisrows):
        if v[pc]:
            f=v[pc];v=[(x-f*y)%P for x,y in zip(v,row)]
    p=next((i for i in range(n) if v[i]),None)
    if p is not None:
        iv=pow(v[p],P-2,P);v=[x*iv%P for x in v];basisrows.append(v);pivs.append(p)
    if len(pivs)==n: print('full rank',n,'at L=',r+1);break
else: print('rank',len(pivs),'of',n)
