# compute W numerically from hp solution, recognize exactly over Q(theta)
import pickle, sys, re, random, cypari2
from mpmath import mp, mpc, mpf, polyroots
from solve import BP, FIX
P=cypari2.Pari(); P.allocatemem(4*10**9)
def tostr(z): return f"({mp.nstr(z.real,mp.dps,min_fixed=-mp.inf,max_fixed=mp.inf)})+I*({mp.nstr(z.imag,mp.dps,min_fixed=-mp.inf,max_fixed=mp.inf)})"
def W_numeric(n,ys,X):
    p=X[:n+1]; q=X[n+1:2*n+2]; c=[mpc(v) for v in FIX]+list(X[2*n+2:])
    # pari polys numeric
    Pp=P('Pol(%s,t)'%('['+','.join(tostr(v) for v in reversed(p))+']'))
    Qp=P('Pol(%s,t)'%('['+','.join(tostr(v) for v in reversed(q))+']'))
    W=P(1); oddcnt={}
    for b in range(6):
        y0,y1=BP[b]
        if b<2: continue
        F=P(tostr(mpc(y1)))*Pp-P(tostr(mpc(y0)))*Qp
        for k,y in enumerate(ys):
            if y==b: F=F/ (P('t')-P(tostr(c[k])))**2
        # F is a polynomial with tiny remainder: take quotient
        W=W*F
    return W
def clean(W):
    # W is a rational function numerically; take numerator/denominator division
    num=P.numerator(W) if P.type(W)=='t_RFRAC' else W
    return W
def recognize(vals,D,dps):
    random.seed(7)
    th=sum(random.randint(-5,5)*v for v in vals)
    m=P.algdep(th,D); fm=P.factor(m)
    best=min(((abs(P.subst(fm[0][k],'x',th)),fm[0][k]) for k in range(int(P.matsize(fm)[0]))),key=lambda z:z[0])
    m=best[1]; d=int(P.poldegree(m))
    exprs=[]
    for v in vals:
        L=P.lindep(P.Vec([th**k for k in range(d)]+[v]))
        c=L[d]
        e=-sum(L[k]*P('th')**k for k in range(d))/c
        err=abs(P.subst(e,'th',th)-v)
        if P.exponent(err)>-3.3*dps*0.6: raise Exception('lindep bad %s'%err)
        exprs.append(e)
    return P.subst(m,'x','th'),exprs
if __name__=="__main__":
    f=sys.argv[1]; D=int(sys.argv[2]); idx=int(sys.argv[3]) if len(sys.argv)>3 else 0
    dps=int(re.search(r'_hp(\d+)',f).group(1)); mp.dps=dps; P.set_real_precision(dps)
    n,prof,ys,sols=pickle.load(open(f,'rb'))
    X=sols[idx]
    # do division properly: build F_b and divisor polys
    p=X[:n+1]; q=X[n+1:2*n+2]; c=[mpc(v) for v in FIX]+list(X[2*n+2:])
    Pp=P('Pol(%s,t)'%('['+','.join(tostr(v) for v in reversed(p))+']'))
    Qp=P('Pol(%s,t)'%('['+','.join(tostr(v) for v in reversed(q))+']'))
    W=P(1)
    for b in range(2,6):
        y0,y1=BP[b]
        F=P(tostr(mpc(y1)))*Pp-P(tostr(mpc(y0)))*Qp
        Dv=P(1)
        for k,y in enumerate(ys):
            if y==b: Dv=Dv*(P('t')-P(tostr(c[k])))**2
        quo=P.divrem(F,Dv)
        r=quo[1]
        W=W*quo[0]
    # strip tiny leading coeffs (infinity in W)
    co=[W.polcoef(k) for k in range(int(P.poldegree(W))+1)]
    mx=max(abs(v) for v in co)
    while abs(co[-1])<mx*P('1e-%d'%(dps//2)): co.pop()
    lc=co[-1]; co=[v/lc for v in co]
    deg=len(co)-1
    g=None
    print('n',n,'prof',prof,'deg W',deg)
    m,ex=recognize(co,D,dps)
    print('field poly',m)
    pickle.dump(dict(n=n,prof=prof,ys=ys,m=str(m),W=[str(e) for e in ex],degW=deg),open(f.replace('.pkl','_W%d.pkl'%idx),'wb'))
