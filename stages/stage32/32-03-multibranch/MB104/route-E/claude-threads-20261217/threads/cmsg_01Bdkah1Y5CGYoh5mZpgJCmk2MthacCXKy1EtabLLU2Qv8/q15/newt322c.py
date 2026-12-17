import numpy as np,sys,pickle,time
rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2])
P=np.polynomial.polynomial
# normalization: + side 4-fold roots at 0 and 1; unknowns c,a3,s1,b1,b2,b3,s2,u1..u4 ; branch values fixed 2i,-2i
def F(v):
    c,a3,s1,b1,b2,b3,s2,u1,u2,u3,u4=v
    p1=P.polyfromroots([0]*4+[1]*4+[a3]*2+[s1])*c
    p2=P.polyfromroots([b1]*4+[b2]*4+[b3]*2+[s2])*c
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
    v=(rng.normal(size=11)+1j*rng.normal(size=11))*10**rng.uniform(-0.5,0.7)+0.5
    v[0]=(rng.normal()+1j*rng.normal())*10**rng.uniform(-3,2)
    ok=False
    for it in range(100):
        f0,M=J(v)
        try: d=np.linalg.solve(M,-f0)
        except: break
        v=v+(0.5 if it<8 else 1.0)*d
        if np.linalg.norm(d)<1e-12*max(1,np.linalg.norm(v)): ok=True;break
        if np.linalg.norm(v)>1e5: break
    if ok:
        c,a3,s1,b1,b2,b3,s2,*u=v
        pts=[0,1,a3,s1];qts=[b1,b2,b3,s2]
        dmin=min([abs(c)]+[abs(pts[i]-pts[j]) for i in range(4) for j in range(i)]+[abs(qts[i]-qts[j]) for i in range(4) for j in range(i)]+[abs(u[i]-u[j]) for i in range(4) for j in range(i)])
        if dmin>1e-5:
            # natural normalization: affine y'=al*y+be with s1->2i, s2->-2i ; R3=c/al^3
            al=4j/(s1-s2); R3=c/al**3
            res.append((v,R3))
pickle.dump(res,open(f'r322c_{sys.argv[1]}.pkl','wb'))
u=[]
for v,R in res:
    if all(abs(R-x)>1e-7 for x in u): u.append(R)
print(sys.argv[1],len(res),u)
