import sys,cypari2
pari=cypari2.Pari(); pari.allocatemem(6*10**9)
fn=sys.argv[1]; p=int(sys.argv[2]); prec=int(sys.argv[3])
Q=pari(open(fn).read())
Qy=pari(str(Q).replace('I','y'))
K=pari.nfinit('y^2+1')
fa=pari.nffactor(K,Qy)[0]
for f in fa:
    f=pari.lift(f); d=int(pari.poldegree(f)); res=[]
    for sgn in [1,-1]:
        ip=sgn*pari.sqrt(pari(f'-1+O({p}^{prec})'))
        g=pari.subst(f,'y',ip)
        g=g*pari(p)**(-min(int(pari.valuation(g.polcoef(k),p)) for k in range(d+1) if g.polcoef(k)!=0))
        fp=pari.factorpadic(g,p,prec)[0]
        es=[]
        for h in fp:
            dh=int(pari.poldegree(h)); H=pari.truncate(pari.lift(h)) if False else sum(pari.truncate(h.polcoef(k))*pari('x')**k for k in range(dh+1))
            H=pari.denominator(pari.content(H))*H if False else H
            nf=pari.nfinit([H,[p]])
            if isinstance(nf, cypari2.gen.Gen) and int(pari.length(nf))==2: nf=nf[0]
            prs=pari.idealprimedec(nf,p)
            es.append((dh,[(int(pr[2]),int(pr[3])) for pr in prs]))
        res.append(es)
    print('factor deg',d, 'embeddings:',res,flush=True)
