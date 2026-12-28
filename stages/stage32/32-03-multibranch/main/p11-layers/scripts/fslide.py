import pickle, sys, time
import flint
from flint import acb, arb, acb_poly, acb_mat, ctx
ctx.prec=800
I=acb(0,1)
X=acb_poly([0,1])
def A(x): return acb(arb(str(x.real)),arb(str(x.imag)))
def mon(c): return acb_poly(list(c)+[acb(1)])
def eqs_J(w,c,m,nc):
    N=mon(w[:m]); D=mon(w[m:2*m]); y=w[2*m:2*m+nc]
    Np=N.derivative(); Dp=D.derivative(); Dpp=Dp.derivative()
    h=(N+2*X*Np)*D-2*X*N*Dp; hp=h.derivative()
    F=[]; J=acb_mat(2*nc,2*m+nc)
    PX=[acb_poly([0]*t+[1]) for t in range(m+1)]
    for i in range(nc):
        yi=y[i]; Ny=N(yi); Dy=D(yi); Npy=Np(yi); Dpy=Dp(yi)
        F.append(yi*Ny**2-c[i]*Dy**2); F.append(h(yi))
        for t in range(m):
            yt=yi**t
            J[2*i,t]=2*yi*Ny*yt; J[2*i,m+t]=-2*c[i]*Dy*yt
            # dh/dN_t = (1+2t) x^t D - 2 x^{t+1} D'
            J[2*i+1,t]=(1+2*t)*yt*Dy-2*yt*yi*Dpy
            # dh/dD_t = x^t (N+2xN'-2tN)
            J[2*i+1,m+t]=yt*(Ny+2*yi*Npy-2*t*Ny)
        J[2*i,2*m+i]=Ny**2+2*yi*Ny*Npy-2*c[i]*Dy*Dpy
        J[2*i+1,2*m+i]=hp(yi)
    return F,J
def solve(J,b):
    return J.solve(acb_mat([[x] for x in b]))
def vmax(v): return max(float(abs(x).mid()) if hasattr(abs(x),'mid') else float(abs(x)) for x in v)
def newton(x,c,m,nc,it=6,tol=1e-200):
    for _ in range(it):
        F,J=eqs_J(x,c,m,nc)
        # reorder: F interleaved e1,e2 matching J rows
        dx=solve(J,[-f for f in F]); dx=[dx[i,0] for i in range(len(x))]
        x=[(a+b).mid() for a,b in zip(x,dx)]
        rel=max(float(abs(d).mid())/(float(abs(a).mid())+1e-300) for d,a in zip(dx,x))
        if rel<tol: return x,True
    return x,False
def track(w,c0,c1,m,nc,maxit=800):
    s=0.0; h=0.05; it=0; dc=[b-a for a,b in zip(c0,c1)]
    while s<1:
        it+=1
        if it>maxit: return None
        h=min(h,1-s)
        cs=[a+s*d for a,d in zip(c0,dc)]
        F,J=eqs_J(w,cs,m,nc)
        y=w[2*m:2*m+nc]; D=mon(w[m:2*m])
        rhs=[]
        for i in range(nc): rhs+= [dc[i]*D(y[i])**2, acb(0)]
        v=solve(J,rhs); v=[v[i,0] for i in range(len(w))]
        wp_=[(a+h*b).mid() for a,b in zip(w,v)]
        c2=[a+(s+h)*d for a,d in zip(c0,dc)]
        x,ok=newton(wp_,c2,m,nc,it=8,tol=1e-40)
        sc=1+max(float(abs(a).mid()) for a in w)
        if ok and max(float(abs(a-b).mid()) for a,b in zip(x,wp_))<0.05*sc:
            w=x; s+=h; h=min(h*1.5,0.1)
            if it%10==0: print('s',round(s,4),flush=True)
        else:
            h/=2
            if h<1e-12:
                print('fail at s',s,'ok',ok,flush=True); return None
    return w
if __name__=='__main__':
    import mpmath as mp
    from slide import crit_poly, fromroots, pval
    mp.mp.dps=200
    res=pickle.load(open('cm12_NDroots.pkl','rb')); m=5; nc=10
    k=int(sys.argv[1]); jsel=int(sys.argv[2]); t0=time.time()
    Nr,Dr=res[k]; N=fromroots(Nr); D=fromroots(Dr)
    h=crit_poly(N,D); y=mp.polyroots(list(reversed(h)),maxsteps=500,extraprec=800)
    c=[yy*pval(N,yy)**2/pval(D,yy)**2 for yy in y]
    Im=mp.mpc(0,1)
    gi=[i for i in range(nc) if abs(c[i]-Im)<1e-10]; print('at i:',gi,'t',time.time()-t0,flush=True)
    c0=[I if abs(c[i]-Im)<1e-10 else -I for i in range(nc)]; c1=list(c0); c1[gi[jsel]]=acb(-1)
    w=[A(N[i]) for i in range(m)]+[A(D[i]) for i in range(m)]+[A(yy) for yy in y]
    x,ok=newton(w,c0,m,nc); print('start newton',ok,flush=True)
    w1=track(w,c0,c1,m,nc)
    if w1: w1,_=newton(w1,c1,m,nc,it=12,tol=1e-220)
    print('slide',None if w1 is None else 'ok','t',time.time()-t0)
    if w1: pickle.dump((k,jsel,[(str(a.real.mid().str(250)),str(a.imag.mid().str(250))) for a in w1]),open(f'slide_{k}_{jsel}.pkl','wb'))
