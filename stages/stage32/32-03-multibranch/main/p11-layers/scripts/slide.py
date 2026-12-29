import mpmath as mp, pickle, sys, random
from mpmath import mpc, mpf
mp.mp.dps=200
I=mpc(0,1)
def pmul(a,b):
    r=[mpc(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def padd(a,b):
    n=max(len(a),len(b)); return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)]
def pval(c,x):
    r=mpc(0)
    for a in reversed(c): r=r*x+a
    return r
def fromroots(rs):  # ascending, monic
    c=[mpc(1)]
    for r in rs: c=padd([0]+c,[-r*x for x in c])
    return c
def deriv(c): return [i*c[i] for i in range(1,len(c))]
def crit_poly(N,D):  # h=(N+2xN')D-2xND'
    Np,Dp=deriv(N),deriv(D)
    a=padd(N,[2*x for x in pmul([0,1],Np)]); a=pmul(a,D)
    b=[2*x for x in pmul([0,1],pmul(N,Dp))]
    return padd(a,[-x for x in b])
def eqs(w,c,m,nc):
    N=list(w[:m])+[mpc(1)]; D=list(w[m:2*m])+[mpc(1)]; y=w[2*m:2*m+nc]
    h=crit_poly(N,D); e1=[];e2=[]
    for i in range(nc):
        e1.append(y[i]*pval(N,y[i])**2-c[i]*pval(D,y[i])**2); e2.append(pval(h,y[i]))
    return e1+e2
def jac(w,c,m,nc,F0):
    n=len(w); J=mp.zeros(len(F0),n); hh=mpf(10)**(-mp.mp.dps//2)
    for k in range(n):
        w2=list(w); w2[k]+=hh; F1=eqs(w2,c,m,nc)
        for r in range(len(F0)): J[r,k]=(F1[r]-F0[r])/hh
    return J
def corrector(x,c,m,nc,it=8):
    for _ in range(it):
        F=eqs(x,c,m,nc); J=jac(x,c,m,nc,F)
        dx=mp.lu_solve(J,mp.matrix([-f for f in F])); x=[x[i]+dx[i] for i in range(len(x))]
        if max(abs(d) for d in dx)<mpf(10)**(-mp.mp.dps+30)*(1+max(abs(a) for a in x)): return x,True
    return x,False
def track(w,c0,c1,m,nc,maxit=600,verbose=False):
    s=mpf(0); h=mpf('0.05'); it=0
    while s<1:
        it+=1
        if it>maxit: return None
        h=min(h,1-s); cs=[a+s*(b-a) for a,b in zip(c0,c1)]; dc=[b-a for a,b in zip(c0,c1)]
        F=eqs(w,cs,m,nc); J=jac(w,cs,m,nc,F)
        N=list(w[:m])+[mpc(1)]; D=list(w[m:2*m])+[mpc(1)]; y=w[2*m:2*m+nc]
        rhs=[dc[i]*pval(D,y[i])**2 for i in range(nc)]+[mpc(0)]*nc
        v=mp.lu_solve(J,mp.matrix(rhs))
        wp_=[w[i]+h*v[i] for i in range(len(w))]; c2=[a+(s+h)*(b-a) for a,b in zip(c0,c1)]
        x,ok=corrector(wp_,c2,m,nc,it=5)
        if ok and max(abs(x[i]-wp_[i]) for i in range(len(w)))<mpf('0.05')*(1+max(abs(a) for a in w)):
            w=x; s+=h; h=min(h*mpf('1.5'),mpf('0.1'))
            if verbose: print('s',mp.nstr(s,5),flush=True)
        else:
            h/=2
            if h<mpf(10)**-12: return None
    return w
if __name__=='__main__':
    res=pickle.load(open('cm12_NDroots.pkl','rb')); m=5; nc=10
    k=int(sys.argv[1]); jsel=int(sys.argv[2])
    Nr,Dr=res[k]; N=fromroots(Nr); D=fromroots(Dr)
    h=crit_poly(N,D); y=mp.polyroots(list(reversed(h)),maxsteps=500,extraprec=800)
    c=[yy*pval(N,yy)**2/pval(D,yy)**2 for yy in y]
    print('values:',[mp.nstr(v,4) for v in c])
    gi=[i for i in range(nc) if abs(c[i]-I)<1e-10]; print('at i:',gi)
    c0=[I if abs(c[i]-I)<1e-10 else -I for i in range(nc)]
    c1=list(c0); c1[gi[jsel]]=mpc(-1)
    w=[N[i] for i in range(m)]+[D[i] for i in range(m)]+list(y)
    w1=track(w,c0,c1,m,nc,verbose=False)
    print('slide result',None if w1 is None else 'ok')
    if w1: pickle.dump((k,jsel,w1,c1),open(f'slide_{k}_{jsel}.pkl','wb'))
