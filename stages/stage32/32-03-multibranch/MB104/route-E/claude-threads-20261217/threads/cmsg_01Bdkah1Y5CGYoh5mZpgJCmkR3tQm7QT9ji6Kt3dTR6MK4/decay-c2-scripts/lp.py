import math, numpy as np
l0=3.05714; al=2*math.pi/l0; sig=math.sqrt(1+al*al)
def simplex_max(c, A, b):
    # max c.x s.t. A x <= b (b>=0), x>=0 ; returns value, x
    m,n=A.shape
    T=np.zeros((m+1,n+m+1)); T[:m,:n]=A; T[:m,n:n+m]=np.eye(m); T[:m,-1]=b; T[m,:n]=-c
    basis=list(range(n,n+m))
    for it in range(5000):
        col=np.argmin(T[m,:-1])
        if T[m,col]>=-1e-12: break
        colv=T[:m,col]; ratios=np.where(colv>1e-12, T[:m,-1]/np.where(colv>1e-12,colv,1), np.inf)
        row=np.argmin(ratios)
        if not np.isfinite(ratios[row]): return np.inf,None
        T[row]/=T[row,col]
        for i in range(m+1):
            if i!=row and T[i,col]!=0: T[i]-=T[i,col]*T[row]
        basis[row]=col
    x=np.zeros(n+m)
    for i,bv in enumerate(basis): x[bv]=T[i,-1]
    return T[m,-1], x[:n]
def build(D, wfun, LS, U):
    rows=[]
    for l in LS:
        w=wfun(l)
        for u in U:
            row=[(2*math.pi/l + (math.sinh(u-d) if u>=d else -math.sinh(min(w,d-u))))/math.cosh(u) for d in D]
            rows.append(row)
    rows.append([1.0]*len(D))   # degenerate components A<=L
    return np.array(rows)
def best_c(D,wfun,LS,U):
    A=build(D,wfun,LS,U); b=np.ones(A.shape[0])
    lo,hi=0.3,0.8
    for _ in range(30):
        c=(lo+hi)/2
        val,x=simplex_max(np.exp(-c*np.array(D)),A,b)
        if val>=c: lo=c
        else: hi=c
    val,x=simplex_max(np.exp(-lo*np.array(D)),A,b)
    return lo,x
if __name__=="__main__":
    D=[0.1*i for i in range(0,31)]
    U=list(np.linspace(0,6,241))
    LS=[l0,3.5,4,5,6,8,12,20]
    wc=lambda l: math.asinh(1/math.sinh(l/2))
    for name,wf in [("none",lambda l:0.0),("std",wc),("0.565*",lambda l: 0.565*wc(l)/wc(l0)),("0.95*",lambda l:0.95*wc(l)/wc(l0))]:
        c,x=best_c(D,wf,LS,U)
        print(name, round(c,4), [(round(D[j],2),round(x[j],3)) for j in range(len(D)) if x[j]>1e-6])
