import pickle, sys, cypari2, re
from mpmath import mp, mpc
P=cypari2.Pari(); P.allocatemem(4*10**9); P.set_real_precision(3000)
def tostr(z): return f"({mp.nstr(z.real,mp.dps,min_fixed=-mp.inf,max_fixed=mp.inf)})+I*({mp.nstr(z.imag,mp.dps,min_fixed=-mp.inf,max_fixed=mp.inf)})"
def recog(f, D):
    n,prof,ys,sols=pickle.load(open(f,'rb'))
    mp.dps=int(re.search(r'_hp(\d+)',f).group(1))
    X=sols[0]
    import random; random.seed(1)
    coeffs=[random.randint(-3,3) for _ in X]
    th=sum(c*x for c,x in zip(coeffs,X))
    P('default(realprecision,%d)'%(mp.dps-10))
    thp=P(tostr(th))
    # algdep over Q using real and imag? use algdep on complex number
    m=P.algdep(thp,D)
    fm=P.factor(m)
    # pick factor vanishing at thp
    best=None
    for k in range(int(P.matsize(fm)[0])):
        g=fm[0][k]
        v=abs(P.subst(g,'x',thp))
        if best is None or v<best[0]: best=(v,g)
    m=best[1]; d=int(P.poldegree(m))
    print('minpoly deg',d,'resid',P('%s'%P.exponent(best[0])) )
    # express each coordinate
    basis=[thp**k for k in range(d)]
    exprs=[]
    for x in X:
        xp=P(tostr(x))
        v=P.lindep(P.concat(P.Vec(basis),[xp]) if False else P('['+','.join(['0']*0)+']') ) if False else None
        L=P.lindep(P('[%s]'%','.join(['th^%d'%k for k in range(d)]+['xx'])).subst('th',thp).subst('xx',xp)) if False else None
        vec=list(basis)+[xp]
        L=P.lindep(P.Vec(vec))
        c=L[d]
        if c==0: raise Exception('lindep fail')
        poly=-sum(L[k]*P('th')**k for k in range(d))/c
        # check
        err=abs(P.subst(poly,'th',thp)-xp)
        exprs.append(poly)
        if P.exponent(err)>-(mp.dps*3): print('warn err',err)
    return n,prof,ys,m,exprs
if __name__=="__main__":
    f=sys.argv[1]; D=int(sys.argv[2])
    n,prof,ys,m,exprs=recog(f,D)
    m=P.subst(m,'x','th')
    print('m=',m)
    pickle.dump((n,prof,ys,str(m),[str(e) for e in exprs]),open(f.replace('.pkl','_exact.pkl'),'wb'))
