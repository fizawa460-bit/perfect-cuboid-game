import sys,itertools,time; sys.path.insert(0,'/home/user/q10')
from t2 import *
typ=sys.argv[1]; Z=loadfull(typ)
if typ=='1111':
    # dedupe by a0
    seen=[];ZZ=[]
    for z in Z:
        if not any(abs(z[0][0]-s[0])+abs(z[0][1]-s[1])<Dm('1e-300') for s in seen): seen.append(z[0]); ZZ.append(z)
    Z=ZZ
n=len(Z); print('n',n,flush=True)
base=[[z[0] for z in Z],[z[1] for z in Z],[z[2] for z in Z],[z[3] for z in Z]]
rng=range(-2,3)
res=[]
t0=time.time()
for e in itertools.product(rng,repeat=4):
    if all(x==0 for x in e): continue
    # canonical sign: first nonzero positive
    if [x for x in e if x][0]<0: continue
    vals=[]
    for k in range(n):
        v=(Dm(1),Dm(0))
        for j in range(4):
            if e[j]: v=mul(v,pw(base[j][k],e[j]))
        vals.append(v)
    co=analyze(vals)
    if co is None: print(e,'NOREC',flush=True); continue
    s2=newton(co,2,n); s3=newton(co,3,n); sp=newtonpi(co,(2,1),n); sq=newtonpi(co,(2,-1),n)
    good23=(len(s2)==1 and len(s3)==1)
    sgn=lambda s: all(k>=0 for k in s) or all(k<=0 for k in s)
    if good23: print('**',e,s2,s3,sp,sq,flush=True)
    res.append((e,len(s2),len(s3)))
print('done',time.time()-t0)
best=sorted(res,key=lambda r:r[1]+r[2])[:10]; print(best)
