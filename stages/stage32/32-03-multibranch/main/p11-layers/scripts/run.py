"""p=11 type (0,1,4,5): seeds by sliding one critical value of the 12 CM legs; then monodromy loops of (1,-1,i,-i).
Resumable: sols.pkl (strings). Usage: python run.py <hours> <workers>"""
import pickle, sys, time, os, random, math
import multiprocessing as mp_
import flint
from flint import acb, arb, acb_poly, acb_mat, ctx
ctx.prec=800
P=11; M=5; NC=10; KS=[0,1,4,5]
ZB=[acb(1),acb(-1),acb(0,1),acb(0,-1)]
GRP=[1]+[2]*4+[3]*5   # which zeta each critical point sits at (index into ZB)
X=acb_poly([0,1])
def mon(c): return acb_poly(list(c)+[acb(1)])
def eqs_J(w,c):
    m=M; nc=NC
    N=mon(w[:m]); D=mon(w[m:2*m]); y=w[2*m:2*m+nc]
    Np=N.derivative(); Dp=D.derivative()
    h=(N+2*X*Np)*D-2*X*N*Dp; hp=h.derivative()
    F=[]; J=acb_mat(2*nc,2*m+nc)
    for i in range(nc):
        yi=y[i]; Ny=N(yi); Dy=D(yi); Npy=Np(yi); Dpy=Dp(yi)
        F.append(yi*Ny**2-c[i]*Dy**2); F.append(h(yi))
        for t in range(m):
            yt=yi**t
            J[2*i,t]=2*yi*Ny*yt; J[2*i,m+t]=-2*c[i]*Dy*yt
            J[2*i+1,t]=(1+2*t)*yt*Dy-2*yt*yi*Dpy
            J[2*i+1,m+t]=yt*(Ny+2*yi*Npy-2*t*Ny)
        J[2*i,2*m+i]=Ny**2+2*yi*Ny*Npy-2*c[i]*Dy*Dpy
        J[2*i+1,2*m+i]=hp(yi)
    return F,J
def solve(J,b): 
    r=J.solve(acb_mat([[x] for x in b])); return [r[i,0] for i in range(len(b))]
def mid(x): return x.mid()
def ab(x): return float(abs(x).mid())
def rel_step(a,b):
    mx=max(ab(y) for y in b)
    return max(ab(x-y)/(ab(y)+1e-9*mx+1e-250) for x,y in zip(a,b))
def newton(x,c,it=8,tol=1e-40):
    rel=1
    for _ in range(it):
        F,J=eqs_J(x,c)
        try: dx=solve(J,[-f for f in F])
        except Exception: return x,False
        x=[mid(a+b) for a,b in zip(x,dx)]
        rel=max(ab(d)/(ab(a)+1e-250) for d,a in zip(dx,x))
        if rel<tol: return x,True
    return x,False
def F_only(w,c):
    m=M; nc=NC
    N=mon(w[:m]); D=mon(w[m:2*m]); y=w[2*m:2*m+nc]
    Np=N.derivative(); Dp=D.derivative()
    h=(N+2*X*Np)*D-2*X*N*Dp; F=[]
    for i in range(nc):
        yi=y[i]; F.append(yi*N(yi)**2-c[i]*D(yi)**2); F.append(h(yi))
    return F
def vel(w,c,dc):
    F,J=eqs_J(w,c); y=w[2*M:2*M+NC]; D=mon(w[M:2*M]); rhs=[]
    for i in range(NC): rhs+=[dc[i]*D(y[i])**2,acb(0)]
    return [mid(x) for x in solve(J,rhs)],J
def track(w,cfun,maxit=3000):
    s=0.0;h=0.05;it=0
    def axpy(w,k,a): return [mid(a_+a*b) for a_,b in zip(w,k)]
    while s<1-1e-15:
        it+=1
        if it>maxit: return None
        h=min(h,1-s)
        try:
            c0,d0=cfun(s); k1,J=vel(w,c0,d0)
            c1,d1=cfun(s+h/2); k2,_=vel(axpy(w,k1,h/2),c1,d1)
            k3,_=vel(axpy(w,k2,h/2),c1,d1)
            c2,d2=cfun(s+h); k4,_=vel(axpy(w,k3,h),c2,d2)
            wp=[mid(a+h*(p+2*q+2*r+t)/6) for a,p,q,r,t in zip(w,k1,k2,k3,k4)]
            # chord corrector at s+h using J from k1 (approx) -> use fresh jacobian once
            F,J2=eqs_J(wp,c2); Jinv=acb_mat([[mid(J2.inv()[i,j]) for j in range(J2.ncols())] for i in range(J2.nrows())]); x=wp; ok=False
            for _ in range(6):
                F=F_only(x,c2); dx=Jinv*acb_mat([[-f] for f in F]); dx=[dx[i,0] for i in range(len(x))]
                x=[mid(a+b) for a,b in zip(x,dx)]
                if max(ab(d)/(ab(a)+1e-250) for d,a in zip(dx,x))<1e-25: ok=True;break
        except Exception as e:
            print('EXC',repr(e),flush=True); ok=False
        if ok and rel_step(x,wp)<1e-3 and rel_step(x,w)<0.3:
            w=x;s+=h;h=min(h*1.8,0.1)
            if VERB and it%20==0: print('  s',round(s,5),'h',h,'it',it,flush=True)
        else:
            h/=2
            if h<1e-10: return None
    return w
def make_loop(rng,amp):
    cf=[[ (rng.gauss(0,1)+1j*rng.gauss(0,1))*amp*rng.choice([1,0.3,0.1,0.03]) for k in range(3)] for j in range(4)]
    def cfun(t):
        zs=[];ds=[]
        for j in range(4):
            z=[1,-1,1j,-1j][j]
            d=0
            for k in range(3):
                e=math.cos(2*math.pi*(k+1)*t)+1j*math.sin(2*math.pi*(k+1)*t)
                z+=cf[j][k]*(e-1); d+=cf[j][k]*2j*math.pi*(k+1)*e
            zs.append(z); ds.append(d)
        c=[acb(arb(repr(z.real)),arb(repr(z.imag))) for z in zs]
        dc=[acb(arb(repr(d.real)),arb(repr(d.imag))) for d in ds]
        return [c[g] for g in IDX],[dc[g] for g in IDX]
    return cfun
VERB=False
IDX=[1]+[2]*4+[3]*5   # zeta indices (0:1,1:-1,2:i,3:-i)  -> critical point groups
def ser(w): return [(x.real.mid().str(260,radius=False),x.imag.mid().str(260,radius=False)) for x in w]
def deser(s): return [acb(arb(a),arb(b)) for a,b in s]
def key(w): return tuple((x.real.mid().str(35,radius=False),x.imag.mid().str(35,radius=False)) for x in w[:2*M])
def valid(w):
    c=[ZB[g] for g in IDX]
    x,ok=newton(w,c,it=6,tol=1e-60)
    if not ok: return None
    y=x[2*M:]
    if min(ab(a-b)/(ab(a)+ab(b)+1e-250) for i,a in enumerate(y) for b in y[i+1:])<1e-30: return None
    return x
def job(args):
    w_ser,seed,amp=args; w=deser(w_ser); rng=random.Random(seed)
    cf=make_loop(rng,amp); r=track(w,cf)
    if r is None: return None
    r=valid(r)
    return None if r is None else ser(r)
def seeds():
    out=[]
    import fslide, mpmath as mpm
    from slide import crit_poly, fromroots, pval
    mpm.mp.dps=200
    res=pickle.load(open('cm12_NDroots.pkl','rb')); Im=mpm.mpc(0,1)
    for k in range(12):
        Nr,Dr=res[k]; N=fromroots(Nr); D=fromroots(Dr)
        y=mpm.polyroots(list(reversed(crit_poly(N,D))),maxsteps=500,extraprec=800)
        c=[yy*pval(N,yy)**2/pval(D,yy)**2 for yy in y]
        gi=[i for i in range(NC) if abs(c[i]-Im)<1e-10]
        c0=[fslide.I if abs(c[i]-Im)<1e-10 else -fslide.I for i in range(NC)]
        w=[fslide.A(N[i]) for i in range(M)]+[fslide.A(D[i]) for i in range(M)]+[fslide.A(yy) for yy in y]
        for js in range(5):
            c1=list(c0); c1[gi[js]]=acb(-1)
            w1=fslide.track(w,c0,c1,M,NC)
            if w1 is None: print('slide fail',k,js); continue
            w1,_=fslide.newton(w1,c1,M,NC,it=12,tol=1e-220)
            # reorder y so that group order = IDX: y at -1 first, then i, then -i
            y1=w1[2*M:]; order=[gi[js]]+[i for i in gi if i!=gi[js]]+[i for i in range(NC) if i not in gi]
            w2=list(w1[:2*M])+[y1[i] for i in order]
            out.append(w2)
    return out
if __name__=='__main__':
    hours=float(sys.argv[1]); nw=int(sys.argv[2]); t0=time.time()
    sols={}
    if os.path.exists('sols.pkl'): sols=pickle.load(open('sols.pkl','rb'))
    else:
        for w in seeds():
            v=valid(w)
            if v is None: continue
            sols[key(v)]=ser(v)
        print('seeds',len(sols),flush=True)
        pickle.dump(sols,open('sols.pkl','wb'))
    rng=random.Random(int(time.time())); last=time.time(); tot=0; fails=0; stall=0
    with mp_.Pool(nw) as pool:
        while time.time()-t0<hours*3600:
            keys=list(sols.keys())
            batch=[(sols[rng.choice(keys)],rng.randrange(10**9),10**rng.uniform(-1.5,0.5)) for _ in range(nw*4)]
            for r in pool.imap_unordered(job,batch):
                tot+=1
                if r is None: fails+=1; continue
                k=key(deser(r))
                if k not in sols: sols[k]=r; stall=0
                else: stall+=1
            if time.time()-last>60:
                pickle.dump(sols,open('sols.tmp','wb')); os.replace('sols.tmp','sols.pkl')
                print(f'{int(time.time()-t0)}s sols {len(sols)} loops {tot} fails {fails}',flush=True); last=time.time()
            if len(sols)>=1100 and stall>200: break
    pickle.dump(sols,open('sols.pkl','wb')); print('final',len(sols))
