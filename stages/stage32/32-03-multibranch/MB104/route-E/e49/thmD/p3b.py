import cypari2; pari=cypari2.Pari(); pari.allocatemem(4*10**9)
pari('N=x+a; D=x+b; W=N*D+2*x*(deriv(N,x)*D-N*deriv(D,x)); F=x^4*N^8-D^8; r=lift(Mod(F,W)); c1=polcoef(r,1,x); c0=polcoef(r,0,x); G=gcd(c1,c0); c1=c1/G; c0=c0/G; R=polresultant(c1,c0,b); fa=factor(R)')
nf=int(pari('#fa[,1]'))
for j in range(1,nf+1):
    P=pari(f'subst(fa[{j},1],a,y)')
    if pari.poldegree(P)<1: continue
    L=pari.pollead(P); d=int(pari.poldegree(P)); Pm=pari.subst(P,'y',pari('y')/L)*L**(d-1); Pm=Pm/pari.pollead(Pm)
    K=pari.nfinit(Pm)
    # b: gcd of c1,c0 over K in variable b
    g=pari(f'gcd(subst(subst(c1,a,Mod(y/{L},{Pm})),b,x),subst(subst(c0,a,Mod(y/{L},{Pm})),b,x))')
    print('factor',P,' gcd in b deg',pari.poldegree(g,'x'))
    if pari.poldegree(g,'x')!=1: continue
    bb=-pari.polcoef(g,0,'x')/pari.polcoef(g,1,'x'); aa=pari(f'Mod(y/{L},{Pm})')
    # nondegeneracy over C
    Nf=pari('x')+aa; Df=pari('x')+bb
    Wf=Nf*Df+2*pari('x')*(Df-Nf)
    ok = (aa!=0 and bb!=0 and aa!=bb)
    disW=pari.poldisc(pari.lift(Wf)) if True else 0
    nd = ok and pari.lift(pari.norm(disW))!=0 and pari.lift(pari.norm(pari.subst(pari.lift(Wf),'x',-aa)))!=0 and pari.lift(pari.norm(pari.subst(pari.lift(Wf),'x',-bb)))!=0
    if not nd: print('  degenerate'); continue
    dec=pari.idealprimedec(K,3)
    for pr in dec:
        va=pari.nfeltval(K,pari.lift(aa),pr)/pr[2]; vb=pari.nfeltval(K,pari.lift(bb),pr)/pr[2]
        print('   prime e=',pr[2],' v(a)=',va,' v(b)=',vb, ' Rconf' if (vb<0 and va>2*vb/3) else '', ' integral' if (va>=0 and vb>=0) else '')
