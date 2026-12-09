# high-precision refinement in the cover's own coordinates, then canonical c=2 form (odd pts over i,-i -> 0,inf)
import sys,pickle,numpy as np,mpmath as mp
def pv(desc,x):
    acc=0
    for c in desc: acc=acc*x+c
    return acc
from multiprocessing import Pool
sys.path.insert(0,'/home/user/perfect-cuboid-game/stages/stage32/32-03-multibranch/MB104/route-E/slack0/numeric-upto5-20261118')
from common import BP,AUT
import os
n=int(os.environ.get('NDEG','7'))
name=sys.argv[1]; src=sys.argv[2]; DPS=int(sys.argv[3]); NP=int(sys.argv[4])
d=pickle.load(open(src,'rb')); prof=tuple(d['prof'])
stab=[(M,perm) for M,perm in AUT if all(prof[perm[y]]==prof[y] for y in range(6))]
Bc=[0,None,1,-1,1j,-1j]   # None = infinity
def cluster(r,e):
    used=set(); out=[]
    prs=sorted((abs(r[i]-r[j]),i,j) for i in range(len(r)) for j in range(i+1,len(r)))
    for dd,i,j in prs:
        if len(out)==e: break
        if i in used or j in used: continue
        used|={i,j}; out.append((r[i]+r[j])/2)
    return out
def job(x):
    x=x[0] if isinstance(x,tuple) else x
    p=np.array(x[:n+1]); q=np.array(x[n+1:])
    # generic source change to avoid infinity
    num=np.polynomial.Polynomial([float(os.environ.get('SA','0.31')),1]); den=np.polynomial.Polynomial([1,float(os.environ.get('SB','-0.23'))])
    sub=lambda c: sum((ck*num**k*den**(n-k) for k,ck in enumerate(c)),np.polynomial.Polynomial([0])).coef
    p=sub(p); q=sub(q); p=p/p[-1]; q=q/p[-1] if False else q/ (sub(np.array(x[:n+1]))[-1])
    # U=p (monic), V=q ; fibre over b: U-bV (b finite), V (b=inf)
    roots=[]
    for y in range(6):
        P=q if Bc[y] is None else p-Bc[y]*q
        r=np.roots(P[::-1]); 
        for z in cluster(list(r),prof[y]): roots.append((y,z))
    if os.environ.get('CRIT'):
        crit=pickle.load(open(os.environ['CRIT'],'rb')); a0=float(os.environ.get('SA','0.31')); b0=float(os.environ.get('SB','-0.23'))
        p0=np.array(x[:n+1]); q0=np.array(x[n+1:]); roots=[]
        for z in crit:
            w=np.polyval(p0[::-1],z)/np.polyval(q0[::-1],z)
            ds=[abs(w-b) if b is not None else 1/abs(w) for b in Bc]; y=int(np.argmin(ds))
            roots.append((y,(z-a0)/(1-b0*z)))
        roots.sort(key=lambda t:t[0])
        from collections import Counter as _C
        print('crit labels',_C(t[0] for t in roots),'min dist',min(ds),flush=True)
    if len(roots)!=2*n-2: return None
    pins=[int(t) for t in os.environ.get('PINS','0,1,2').split(',')]  # pin first three double roots
    U0=list(p[:n]); V0=list(q)
    free_r=[i for i in range(len(roots)) if i not in pins]
    mp.mp.dps=40
    X=[mp.mpc(c) for c in U0+V0]+[mp.mpc(roots[i][1]) for i in free_r]
    pinv=[mp.mpc(complex(np.round(roots[i][1].real,12)+1j*np.round(roots[i][1].imag,12))) for i in pins]
    def unpack(X):
        U=list(X[:n])+[mp.mpf(1)]; V=list(X[n:2*n+1]); R=list(pinv)+list(X[2*n+1:])
        return U,V,R
    def Fs(X):
        U,V,R=unpack(X); out=[]
        for (y,_),r in zip(roots,R):
            if Bc[y] is None: P=V
            else: P=[U[k]-Bc[y]*V[k] for k in range(n+1)]
            val=pv(P[::-1],r); dP=[k*P[k] for k in range(1,n+1)]; dval=pv(dP[::-1],r)
            out+= [val,dval]
        return out
    prec=30
    def jac(X,dps):
        mp.mp.dps=dps; Fv=Fs(X); J=mp.matrix(len(X),len(X)); h0=mp.mpf(10)**(-(dps//2))
        for k in range(len(X)):
            h=h0*(1+abs(X[k])); XX=list(X); XX[k]+=h; Fk=Fs(XX)
            for i in range(len(X)): J[i,k]=(Fk[i]-Fv[i])/h
        return J,Fv
    while True:
        if prec<=200:
            mp.mp.dps=prec+20
            for it in range(40):
                J,Fv=jac(X,prec+20)
                dx=mp.lu_solve(J,mp.matrix(Fv)); X=[X[k]-dx[k] for k in range(len(X))]
                if max(abs(t) for t in dx)<mp.mpf(10)**(-prec): break
        else:
            lo=prec//2+40; J,_=jac(X,lo)
            for it in range(6):
                mp.mp.dps=prec+20; Fv=Fs(X)
                mp.mp.dps=lo; dx=mp.lu_solve(J,mp.matrix([+f for f in Fv]))
                mp.mp.dps=prec+20; X=[X[k]-dx[k] for k in range(len(X))]
                if max(abs(t) for t in dx)<mp.mpf(10)**(-prec): break
        if prec>=DPS: break
        prec=min(DPS,prec*2)
    mp.mp.dps=DPS+20
    err=max(abs(t) for t in Fs(X))
    if err>mp.mpf(10)**(-int(DPS*0.9)): return ('fail',float(mp.log10(err)))
    U,V,R=unpack(X)
    res=[]
    for M,perm in stab:
        # target map g∘f then Mo: w->(w-i)/(w+i)
        Mm=np.array(M,complex); Mm=Mm/Mm.flat[np.argmax(np.abs(Mm))]
        ex=[]
        for t in Mm.flat:
            re=round(t.real*4)/4; im=round(t.imag*4)/4
            if abs(t-(re+1j*im))>1e-9: raise ValueError('nonexact Mobius')
            ex.append(mp.mpc(mp.mpf(re),mp.mpf(im)))
        a,b,c,dd=ex
        P=[a*U[k]+b*V[k] for k in range(n+1)]; Q=[c*U[k]+dd*V[k] for k in range(n+1)]
        A=[P[k]-1j*Q[k] for k in range(n+1)]; Bq=[P[k]+1j*Q[k] for k in range(n+1)]
        yi=[y for y in range(6) if perm[y]==4][0]; ym=[y for y in range(6) if perm[y]==5][0]
        def fib(y):
            dbl=[r for (yy,_),r in zip(roots,R) if yy==y]
            Pl=V if Bc[y] is None else [U[k]-Bc[y]*V[k] for k in range(n+1)]
            # divide by prod (x-r)^2 -> linear
            Q_=Pl[::-1]
            for r in dbl:
                for _ in range(2):
                    out=[Q_[0]]
                    for c_ in Q_[1:]: out.append(c_+out[-1]*r)
                    Q_=out[:-1]
            if len(Q_)!=2: return None,dbl
            return -Q_[1]/Q_[0],dbl
        al,da=fib(yi); be,db=fib(ym)
        if al is None or be is None: return ('badsplit',0)
        Minv=lambda z:(z-al)/(be-z); Mf=lambda t:(be*t+al)/(t+1)
        f=lambda t: pv(A[::-1],Mf(t))/pv(Bq[::-1],Mf(t))
        zN=[Minv(z) for z in da]; zD=[Minv(z) for z in db]
        t0=mp.mpc('0.37','0.21')
        kap=f(t0)/(t0*mp.fprod([(t0-z)**2 for z in zN])/mp.fprod([(t0-z)**2 for z in zD]))
        Nr=[z*kap for z in zN]; Dr=[z*kap for z in zD]
        def e(r):
            c=[mp.mpc(1)]
            for z in r: c=[ (c[k-1] if k>0 else 0) - z*(c[k] if k<len(c) else 0) for k in range(len(c)+1)]
            # c is ascending? build monic poly prod(x-z): use mp.polyroots inverse
            co=[mp.mpc(1)]
            for z in r:
                co=[mp.mpc(0)]+co
                for k in range(len(co)-1): co[k]-=z*co[k+1]
            return co[:-1]
        res.append([mp.nstr(t,DPS-20) for t in e(Nr)+e(Dr)])
    return ('ok',float(mp.log10(err+mp.mpf(10)**(-DPS-50))),res)
def job_safe(x):
    try: return job(x)
    except Exception as e: return ('err',str(e)[:80])
if __name__=='__main__':
    covs=d['covers']
    lim=int(sys.argv[5]) if len(sys.argv)>5 else len(covs)
    import time; t0=time.time(); out=[]
    if os.path.exists(f'o7_{name}_{DPS}.part.pkl'): out=pickle.load(open(f'o7_{name}_{DPS}.part.pkl','rb')); print('resume',len(out),flush=True)
    st=len(out)
    with Pool(NP) as P:
        for k,o in enumerate(P.imap(job_safe,covs[st:lim],chunksize=1)):
            out.append(o)
            if k%10==0: print('done',st+k+1,round(time.time()-t0),'s',flush=True)
            if (st+k)%100==99: pickle.dump(out,open(f'o7_{name}_{DPS}.part.pkl','wb'))
    from collections import Counter
    print(name,Counter((o[0] if o else 'none') for o in out),flush=True)
    pickle.dump(out,open(f'o7_{name}_{DPS}.pkl','wb'))
