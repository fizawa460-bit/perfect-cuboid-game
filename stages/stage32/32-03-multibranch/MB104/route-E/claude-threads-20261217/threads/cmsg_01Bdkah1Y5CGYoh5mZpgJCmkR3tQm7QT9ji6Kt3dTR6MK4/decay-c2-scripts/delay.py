import math, numpy as np
l0=3.05714; al=2*math.pi/l0; sig=math.sqrt(1+al*al)
def wc(l): return math.asinh(1/math.sinh(l/2))
U=np.concatenate([np.linspace(0,3,3001),np.linspace(3.001,25,2000)])
X=np.cosh(U)
def F(nu, l, collar=True, wfun=wc):
    w=wfun(l) if collar else 0.0
    out=np.zeros_like(U)
    for d,v in nu:
        up=np.sinh(np.maximum(U-d,0))
        dn=np.sinh(np.minimum(w,np.maximum(d-U,0)))
        out+=v*(up-dn)
    return out
LS=np.concatenate([np.linspace(l0,6,60),np.linspace(6.1,40,60)])
def S(nu, collar=True, wfun=wc):
    N=sum(v for d,v in nu); best=-1e9
    for l in LS:
        r=np.max((2*math.pi*N/l+F(nu,l,collar,wfun))/X)
        best=max(best,r)
    # degenerate components: A<=L => need ratio>= N (A(r+d)<=A(r)<=L)
    return max(best,N)
def croot(nu,Sv):
    lo,hi=1e-6,5.0
    for _ in range(100):
        c=(lo+hi)/2
        if sum(v*math.exp(-c*d) for d,v in nu)/Sv - c>0: lo=c
        else: hi=c
    return lo
if __name__=="__main__":
    print("sigma",sig,"1/sigma",1/sig,"wc(l0)",wc(l0))
    for collar in [False,True]:
        for d in [0,0.1,0.2,0.3,0.4,0.5,0.6,0.8,1.0,1.3,1.6,2.0]:
            nu=[(d,1.0)]; Sv=S(nu,collar); print(collar,d,round(Sv,5),round(croot(nu,Sv),5))
