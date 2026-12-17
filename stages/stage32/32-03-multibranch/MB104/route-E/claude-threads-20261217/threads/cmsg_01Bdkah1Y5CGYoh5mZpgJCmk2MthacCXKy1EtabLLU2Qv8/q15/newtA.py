import numpy as np,sys
rng=np.random.default_rng(int(sys.argv[1]))
P=np.polynomial.polynomial
def F(v):
    c,a1,a2,b1,b2,u1,u2,u3,u4=v
    p1=P.polyfromroots([a1]*4+[a2]*4+[2j])*c
    p2=P.polyfromroots([b1]*4+[b2]*4+[-2j])*c
    q=P.polyfromroots([u1,u1,u2,u2,u3,u3,u4,u4])*4j
    r=P.polyadd(P.polysub(p1,p2),q)
    return r[:9]
def J(v,h=1e-7):
    f0=F(v);M=np.zeros((9,9),complex)
    for k in range(9):
        w=v.copy();w[k]+=h;M[:,k]=(F(w)-f0)/h
    return f0,M
res=[]
for t in range(4000):
    v=(rng.normal(size=9)+1j*rng.normal(size=9))*1.5
    v[0]=rng.normal()+1j*rng.normal()
    ok=False
    for it in range(80):
        f0,M=J(v)
        try: d=np.linalg.solve(M,-f0)
        except: break
        v=v+d
        if np.linalg.norm(d)<1e-13: ok=True;break
        if np.linalg.norm(v)>1e4: break
    if ok:
        c,a1,a2,b1,b2,*u=v
        dmin=min(abs(a1-a2),abs(b1-b2),abs(a1-2j),abs(a2-2j),abs(b1+2j),abs(b2+2j),min(abs(u[i]-u[j]) for i in range(4) for j in range(i)),abs(c))
        if dmin>1e-5: res.append(c)
cs=np.array(res)
u=[]
for c in cs:
    if all(abs(c-x)>1e-8 for x in u): u.append(c)
print(len(res),u)
