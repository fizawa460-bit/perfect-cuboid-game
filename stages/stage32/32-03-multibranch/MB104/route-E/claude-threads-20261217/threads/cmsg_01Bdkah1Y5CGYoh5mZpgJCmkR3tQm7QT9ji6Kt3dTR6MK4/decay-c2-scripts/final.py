import math, numpy as np
from lp import simplex_max
l0=2*math.acosh(1+math.sqrt(2)); al=2*math.pi/l0; sig=math.sqrt(1+al*al)
ws=lambda l: math.asinh(1/math.sinh(l/2))
def rowvals(D,l,u):
    w=ws(l)
    return [(2*math.pi/l + (math.sinh(u-d) if u>=d else -math.sinh(min(w,d-u))))/math.cosh(u) for d in D]
def build(D,LS,U):
    A=[rowvals(D,l,u) for l in LS for u in U]; A.append([1.0]*len(D)); return np.array(A)
def solve(D,LS,U):
    A=build(D,LS,U); b=np.ones(A.shape[0]); lo,hi=0.43,0.6
    for _ in range(34):
        c=(lo+hi)/2; v,x=simplex_max(np.exp(-c*np.array(D)),A,b)
        if v>=c: lo=c
        else: hi=c
    v,x=simplex_max(np.exp(-lo*np.array(D)),A,b); return lo,x
def S_fine(nu):
    D=[d for d,v in nu]; V=np.array([v for d,v in nu])
    best=(-1,None)
    Ls=list(np.linspace(l0,8,400))+list(np.linspace(8,200,400))
    U=np.concatenate([np.linspace(0,4,8001),np.linspace(4,40,2000)])
    for l in Ls:
        w=ws(l)
        F=np.zeros_like(U)
        for d,v in nu:
            F+=v*np.where(U>=d,np.sinh(np.maximum(U-d,0)),-np.sinh(np.minimum(w,np.maximum(d-U,0))))
        r=(2*math.pi*V.sum()/l+F)/np.cosh(U); k=np.argmax(r)
        if r[k]>best[0]: best=(r[k],(l,U[k]))
    return best
if __name__=="__main__":
    D=[0.05*i for i in range(0,41)]
    LS=[l0,3.2,3.4,3.7,4,4.5,5,6,8,12,20,40]
    U=list(np.linspace(0,5,201))+[6,8,10,15,20]
    c,x=solve(D,LS,U)
    nu=[(D[j],x[j]) for j in range(len(D)) if x[j]>1e-9]
    print("LP c=",c); print(nu)
    # rescale and verify on fine grid
    S,arg=S_fine(nu); N=sum(v for d,v in nu)
    S=max(S,N)
    lo,hi=0.3,0.7
    for _ in range(60):
        cc=(lo+hi)/2
        if sum(v*math.exp(-cc*d) for d,v in nu)/S-cc>0: lo=cc
        else: hi=cc
    print("fine S=%.6f at %s, N=%.4f, c_verified=%.5f"%(S,arg,N,lo))
    mu=[(d,v/S) for d,v in nu]
    pref=1+sum(m*(1-math.exp(-lo*d)) for d,m in mu)/lo
    print("r2=arcsinh(N/S)=%.4f, prefactor=%.4f"%(math.asinh(N/S),pref))
