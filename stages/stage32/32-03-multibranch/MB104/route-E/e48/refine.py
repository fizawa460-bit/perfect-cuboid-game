import sys,pickle,mpmath as mp
n=int(sys.argv[1]); DPS=int(sys.argv[2]); m=(n-1)//2
data=pickle.load(open(f'canon{n}.pkl','rb'))
Bv=[1,-1,1j,-1j]
def refine(N,D,dbl):
    mp.mp.dps=30
    roots=[]; 
    for y in range(2,6):
        for r in dbl[y]: roots.append((Bv[y-2],r))
    x=[mp.mpc(v) for v in list(N)+list(D)]+[mp.mpc(r) for _,r in roots]
    def Fs(x):
        Nc=x[:m]; Dc=x[m:2*m]; R=x[2*m:]
        def Np(t): return t**m+sum(Nc[j]*t**j for j in range(m))
        def Dp(t): return t**m+sum(Dc[j]*t**j for j in range(m))
        def dN(t): return m*t**(m-1)+sum(j*Nc[j]*t**(j-1) for j in range(1,m))
        def dD(t): return m*t**(m-1)+sum(j*Dc[j]*t**(j-1) for j in range(1,m))
        out=[]
        for (b,_),r in zip(roots,R):
            out.append(r*Np(r)**2-b*Dp(r)**2)
            out.append(Np(r)**2+2*r*Np(r)*dN(r)-2*b*Dp(r)*dD(r))
        return out
    prec=30
    while True:
        mp.mp.dps=prec+20
        for it in range(8):
            Fv=Fs(x); J=mp.matrix(len(x),len(x)); h=mp.mpf(10)**(-(prec//2+5))
            for k in range(len(x)):
                xx=list(x); xx[k]+=h; Fk=Fs(xx)
                for i in range(len(x)): J[i,k]=(Fk[i]-Fv[i])/h
            dx=mp.lu_solve(J,mp.matrix(Fv)); x=[x[k]-dx[k] for k in range(len(x))]
            if max(abs(v) for v in dx)<mp.mpf(10)**(-prec): break
        if prec>=DPS: break
        prec=min(DPS,prec*2)
    return x[:2*m], max(abs(v) for v in Fs(x))
res=[]
for i,(N,D,dbl) in enumerate(data):
    c,err=refine(N,D,dbl); res.append((tuple(len(dbl[y]) for y in range(2,6)),[mp.nstr(v,DPS) for v in c],mp.nstr(err,3)))
    if i%50==0: print(i,res[-1][2],flush=True)
pickle.dump(res,open(f'hp{n}_{DPS}.pkl','wb'))
