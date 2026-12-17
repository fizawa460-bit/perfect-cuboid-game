import numpy as np,sys,pickle,time
rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2])
P=np.polynomial.polynomial
def F(v):
    c,p1,p0,q0,r1,r0,s0,t3,t2,t1,t0=v
    A=P.polymul(P.polypow([p0,p1,1],4),P.polymul(P.polypow([q0,1],2),[-2j,1]))
    B=P.polymul(P.polypow([r0,r1,1],4),P.polymul(P.polypow([s0,1],2),[2j,1]))
    S=np.array([t0,t1,t2,t3,1]);Q=P.polymul(S,S)
    r=np.zeros(12,complex); r[:len(A)]+=c*A; r[:len(B)]-=c*B; r[:len(Q)]+=4j*Q
    return r[:11]
def J(v,h=1e-7):
    f0=F(v);M=np.zeros((11,11),complex)
    for k in range(11):
        w=v.copy();w[k]+=h;M[:,k]=(F(w)-f0)/h
    return f0,M
res=[];t0=time.time()
for t in range(N):
    sc=10**rng.uniform(-0.5,0.8)
    v=(rng.normal(size=11)+1j*rng.normal(size=11))
    v[1:]*=np.array([sc,sc**2,sc,sc,sc**2,sc,sc,sc**2,sc**3,sc**4])
    v[0]=(rng.normal()+1j*rng.normal())*10**rng.uniform(-3,1)
    ok=False
    for it in range(120):
        f0,M=J(v)
        try: d=np.linalg.solve(M,-f0)
        except: break
        nd=np.linalg.norm(d); lam=min(1.0,2.0/nd) if it<15 else 1.0
        v=v+lam*d
        if nd<1e-12*max(1,np.linalg.norm(v)): ok=True;break
        if np.linalg.norm(v)>1e6: break
    if ok:
        c,p1,p0,q0,r1,r0,s0,t3,t2,t1,t0=v
        ra=np.roots([1,p1,p0]);rb=np.roots([1,r1,r0]);rs=np.roots([1,t3,t2,t1,t0])
        pts=list(ra)+[-q0,2j];qts=list(rb)+[-s0,-2j]
        dmin=min([abs(c)]+[abs(pts[i]-pts[j]) for i in range(4) for j in range(i)]+[abs(qts[i]-qts[j]) for i in range(4) for j in range(i)]+[abs(rs[i]-rs[j]) for i in range(4) for j in range(i)])
        if dmin>1e-5: res.append(v)
pickle.dump(res,open(f'rsf_{sys.argv[1]}.pkl','wb'))
u=[]
for v in res:
    if all(abs(v[0]-x)>1e-7 for x in u): u.append(v[0])
print(sys.argv[1],len(res),len(u),[complex(round(x.real,6),round(x.imag,6)) for x in u],time.time()-t0)
