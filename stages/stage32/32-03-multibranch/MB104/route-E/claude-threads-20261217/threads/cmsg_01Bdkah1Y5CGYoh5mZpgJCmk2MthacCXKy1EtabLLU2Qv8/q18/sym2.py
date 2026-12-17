import numpy as np,sys,pickle
p=int(sys.argv[1]); seed=int(sys.argv[2]); N=int(sys.argv[3])
k=(p-3)//4; nv=2*k+2
rng=np.random.default_rng(seed)
P=np.polynomial.polynomial
def F(v):
    c=v[0]; a=v[1:k+1]; aB=v[k+1]; U=v[k+2:]
    fp=P.polyfromroots(list(np.repeat(a,4))+[aB,aB]+[2j])
    fm=fp*np.array([(-1)**j for j in range(len(fp))])
    q=P.polyfromroots(list(np.repeat(U,2)))
    r=np.zeros(p+1,complex); r[:len(fp)]+=c*(fp+fm)
    q2=np.zeros(p+1,complex); q2[0:2*len(q):2]=q
    r+=4j*q2
    return r[0:p:2]
def J(v,h=1e-7):
    f0=F(v);M=np.zeros((nv,nv),complex)
    for j in range(nv):
        w=v.copy();w[j]+=h;M[:,j]=(F(w)-f0)/h
    return f0,M
res=[]
for t in range(N):
    v=(rng.normal(size=nv)+1j*rng.normal(size=nv))*10**rng.uniform(-0.5,0.7)
    v[0]=(rng.normal()+1j*rng.normal())*10**rng.uniform(-3,0.5)
    ok=False
    for it in range(200):
        f0,M=J(v)
        try: d=np.linalg.solve(M,-f0)
        except: break
        v=v+(0.3 if it<30 else 1.0)*d
        if np.linalg.norm(d)<1e-12*max(1,np.linalg.norm(v)): ok=True;break
        if np.linalg.norm(v)>1e5: break
    if ok:
        a=list(v[1:k+1])+[v[k+1],2j]; pts=a+[-x for x in a]; U=v[k+2:]
        dl=[abs(v[0])]+[abs(pts[i]-pts[j]) for i in range(len(pts)) for j in range(i)]+[abs(U[i]-U[j]) for i in range(k) for j in range(i)]+list(abs(U))
        dl+=[abs(U[i]-x*x) for i in range(k) for x in a]
        if min(dl)>1e-5: res.append(v)
u=[]
for v in res:
    if all(abs(v[0]-x)>1e-7 for x in u): u.append(v[0])
pickle.dump(res,open(f'sym{p}_{seed}.pkl','wb'))
print(p,seed,len(res),u,flush=True)
