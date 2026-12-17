import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]))
def P(v):
    a0,b0,c0,d0=v
    A=np.array([1,a0]);B=np.array([1,b0]);C=np.array([1,c0]);D=np.array([1,d0])
    p1=np.polymul(np.polymul([1,-1],np.polymul(np.polymul(A,A),np.polymul(A,A))),np.polymul(B,B))
    p2=np.polymul(np.polymul([1,1],np.polymul(np.polymul(C,C),np.polymul(C,C))),np.polymul(D,D))
    return p1-p2  # len 8, z^7..z^0
def F(v):
    p=P(v); lam=p[3]
    if abs(lam)<1e-12: return None
    r=p[3:]/lam  # degree4 monic
    q=np.zeros(3,complex);q[0]=1;q[1]=r[1]/2;q[2]=(r[2]-q[1]**2)/2
    rem=r-np.polymul(q,q)
    return np.array([p[1],p[2],rem[3],rem[4]])
def J(v,h=1e-7):
    f0=F(v);M=np.zeros((4,4),complex)
    for j in range(4):
        w=v.copy();w[j]+=h;M[:,j]=(F(w)-f0)/h
    return M
cs=[]
for t in range(int(sys.argv[2])):
    v=(rng.normal(size=4)+1j*rng.normal(size=4))
    for it in range(60):
        f=F(v)
        if f is None or not np.all(np.isfinite(f)): break
        if np.linalg.norm(f)<1e-12:
            if abs(v[0]-v[2])>1e-4:
                c=1/(2*P(v)[3]); sym=abs(v[0]+v[2])<1e-6
                if not any(abs(c-x)<1e-7 and s==sym for x,s in cs): cs.append((c,sym))
            break
        try: dv=np.linalg.solve(J(v),-f)
        except: break
        v=v+dv
for c,s in cs: print(c,s)
