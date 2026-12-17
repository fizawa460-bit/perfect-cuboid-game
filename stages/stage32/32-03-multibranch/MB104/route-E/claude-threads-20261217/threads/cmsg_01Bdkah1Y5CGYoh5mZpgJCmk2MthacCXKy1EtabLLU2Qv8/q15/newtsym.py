import numpy as np,sys,pickle,time
rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2])
P=np.polynomial.polynomial
def F(v):
    c,a1,a2,a3,U1,U2=v
    fp=P.polyfromroots([a1]*4+[a2]*4+[a3]*2+[2j])
    fm=fp*np.array([(-1)**k for k in range(len(fp))])
    q=P.polyfromroots([U1,U1,U2,U2])  # in Y=y^2
    r=np.zeros(12,complex); r[:len(fp)]+=c*(fp+fm)
    q2=np.zeros(12,complex); q2[0:2*len(q):2]=q
    r+=4j*q2
    return r[0:11:2]
def J(v,h=1e-7):
    f0=F(v);M=np.zeros((6,6),complex)
    for k in range(6):
        w=v.copy();w[k]+=h;M[:,k]=(F(w)-f0)/h
    return f0,M
res=[]
for t in range(N):
    v=(rng.normal(size=6)+1j*rng.normal(size=6))*10**rng.uniform(-1,1.3)
    v[0]=(rng.normal()+1j*rng.normal())*10**rng.uniform(-3,1)
    ok=False
    for it in range(100):
        f0,M=J(v)
        try: d=np.linalg.solve(M,-f0)
        except: break
        v=v+(0.5 if it<8 else 1.0)*d
        if np.linalg.norm(d)<1e-12*max(1,np.linalg.norm(v)): ok=True;break
        if np.linalg.norm(v)>1e5: break
    if ok:
        c,a1,a2,a3,U1,U2=v
        pts=[a1,a2,a3,2j]+[-a1,-a2,-a3,-2j]
        dmin=min([abs(c),abs(U1-U2),abs(U1),abs(U2)]+[abs(pts[i]-pts[j]) for i in range(8) for j in range(i)])
        if dmin>1e-5: res.append(v)
pickle.dump(res,open(f'rsym_{sys.argv[1]}.pkl','wb'))
u=[]
for v in res:
    if all(abs(v[0]-x)>1e-7 for x in u): u.append(v[0])
print(sys.argv[1],len(res),u)
