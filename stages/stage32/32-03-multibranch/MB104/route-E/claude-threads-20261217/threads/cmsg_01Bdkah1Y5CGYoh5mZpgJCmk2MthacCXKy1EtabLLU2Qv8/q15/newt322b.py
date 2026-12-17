import numpy as np,sys,pickle,time
rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2])
P=np.polynomial.polynomial
def F(v):
    c,a1,a2,a3,b1,b2,b3,u1,u2,u3,u4=v
    p1=P.polyfromroots([a1]*4+[a2]*4+[a3]*2+[2j])*c
    p2=P.polyfromroots([b1]*4+[b2]*4+[b3]*2+[-2j])*c
    q=P.polyfromroots([u1,u1,u2,u2,u3,u3,u4,u4])*4j
    r=np.zeros(12,complex); r[:len(p1)]+=p1; r[:len(p2)]-=p2; r[:len(q)]+=q
    return r[:11]
def J(v,h=1e-7):
    f0=F(v);M=np.zeros((11,11),complex)
    for k in range(11):
        w=v.copy();w[k]+=h;M[:,k]=(F(w)-f0)/h
    return f0,M
res=[];t0=time.time()
for t in range(N):
    v=(rng.normal(size=11)+1j*rng.normal(size=11))*10**rng.uniform(-0.7,1.5)
    v[0]=(rng.normal()+1j*rng.normal())*10**rng.uniform(-4,2)
    ok=False
    for it in range(100):
        f0,M=J(v)
        try: d=np.linalg.solve(M,-f0)
        except: break
        lam=1.0 if it>10 else 0.5
        v=v+lam*d
        if np.linalg.norm(d)<1e-12*max(1,np.linalg.norm(v)): ok=True;break
        if np.linalg.norm(v)>1e5: break
    if ok:
        c,a1,a2,a3,b1,b2,b3,*u=v
        pts=[a1,a2,a3,2j];qts=[b1,b2,b3,-2j]
        dmin=min([abs(c)]+[abs(pts[i]-pts[j]) for i in range(4) for j in range(i)]+[abs(qts[i]-qts[j]) for i in range(4) for j in range(i)]+[abs(u[i]-u[j]) for i in range(4) for j in range(i)])
        if dmin>1e-5: res.append(v)
pickle.dump(res,open(f'r322b_{sys.argv[1]}.pkl','wb'))
u=[]
for v in res:
    if all(abs(v[0]-x)>1e-7 for x in u): u.append(v[0])
print(sys.argv[1],len(res),len(u),time.time()-t0)
