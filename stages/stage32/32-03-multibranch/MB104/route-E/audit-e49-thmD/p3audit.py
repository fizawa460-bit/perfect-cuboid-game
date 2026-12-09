import cypari2; pari=cypari2.Pari(); pari.allocatemem(2*10**9)
pari('N=x+a; D=x+b; W=N*D+2*x*(deriv(N,x)*D-N*deriv(D,x)); F=x^4*N^8-D^8; r=lift(Mod(F,W)); c1=polcoef(r,1,x); c0=polcoef(r,0,x); G=gcd(c1,c0); c1=c1/G; c0=c0/G; fa=factor(polresultant(c1,c0,b))')
nf=int(pari('#fa[,1]')); tot=0
for j in range(1,nf+1):
    pari(f'P=subst(fa[{j},1],a,y)')
    if int(pari('poldegree(P)'))<1: continue
    pari('L=pollead(P); d=poldegree(P); Pm=subst(P,y,y/L)*L^(d-1); Pm=Pm/pollead(Pm); K=nfinit(Pm); aa=Mod(y/L,Pm)')
    pari('g=gcd(subst(subst(c1,a,aa),b,x),subst(subst(c0,a,aa),b,x))')
    if int(pari('poldegree(g,x)'))!=1: print('skip',pari('P')); continue
    pari('bb=-polcoef(g,0,x)/polcoef(g,1,x); Wf=subst(subst(W,a,aa),b,bb); dW=poldisc(Wf)')  # stays polmod
    # proper nondegeneracy: all as polmods
    dW=pari('dW'); wa=pari('subst(Wf,x,-aa)'); wb=pari('subst(Wf,x,-bb)'); w0=pari('subst(Wf,x,0)')
    crit_vals=pari('[subst(x^4*(x+aa)^8-(x+bb)^8,x,0)]')
    nd = all(pari(f'{v}!=0')==1 for v in ['aa','bb','aa-bb','dW','subst(Wf,x,-aa)','subst(Wf,x,-bb)','subst(Wf,x,0)'])
    print('P=',pari('P'),' deg',pari('d'),' nondeg(correct check)=',nd, ' disc W=',pari('dW') if not nd else '')
    if not nd: continue
    tot+=int(pari('d'))
    for pr in pari('idealprimedec(K,3)'):
        pari.setdebugmem if False else None
        e=int(pr[2]); va=pari.nfeltval(pari('K'),pari('lift(aa)'),pr)/e; vb=pari.nfeltval(pari('K'),pari('lift(bb)'),pr)/e
        line=f'   e={e} f={pr[3]} v(a)={va} v(b)={vb}'
        if va>=0 and vb>=0:
            # reduce mod pr: check nondegenerate over residue field
            mp=pari('nfmodprinit')(pari('K'),pr)
            ra=pari.nfmodpr(pari('K'),pari('lift(aa)'),mp); rb=pari.nfmodpr(pari('K'),pari('lift(bb)'),mp)
            Wr=pari('x^2')+(-ra+3*rb)*pari('x')+ra*rb
            Fr=pari('x^4')*(pari('x')+ra)**8-(pari('x')+rb)**8
            ok=[ra!=0, rb!=0, ra!=rb, pari.poldisc(Wr)!=0, pari.subst(Wr,'x',-ra)!=0, pari.subst(Wr,'x',-rb)!=0, (Fr % Wr)==0]
            line+=f'  integral; mod-p checks (a,b,a-b,discW,W(-a),W(-b),W|F) = {ok}'
        elif vb<0 and va>2*vb/3: line+='  R-config'
        else: line+='  NEITHER?'
        print(line)
print('total nondegenerate legs',tot)
