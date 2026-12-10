# p=3: sign-cover constant c (y^2 = c * prod_{odd b}(t-b)) vs reduction type (G/R) at primes above 3
import cypari2; pari=cypari2.Pari(); pari.allocatemem(2*10**9)
pari('N=x+a; D=x+b; W=N*D+2*x*(deriv(N,x)*D-N*deriv(D,x)); F=x^4*N^8-D^8; r=lift(Mod(F,W)); c1=polcoef(r,1,x); c0=polcoef(r,0,x); G=gcd(c1,c0); c1=c1/G; c0=c0/G; fa=factor(polresultant(c1,c0,b))')
pari('DS=poldisc(x*N^2-t*D^2,x)')   # polynomial in t,a,b
print('disc =',pari('factor(DS)'))
nf=int(pari('#fa[,1]'))
for j in range(1,nf+1):
    pari(f'P=subst(fa[{j},1],a,y)')
    if int(pari('poldegree(P)'))<1: continue
    pari('L=pollead(P); d=poldegree(P); Pm=subst(P,y,y/L)*L^(d-1); Pm=Pm/pollead(Pm); K=nfinit(Pm); aa=Mod(y/L,Pm)')
    pari('g=gcd(subst(subst(c1,a,aa),b,x),subst(subst(c0,a,aa),b,x))')
    if int(pari('poldegree(g,x)'))!=1: continue
    pari('bb=-polcoef(g,0,x)/polcoef(g,1,x); Wf=subst(subst(W,a,aa),b,bb); dW=poldisc(Wf)')
    nd = all(pari(f'{v}!=0')==1 for v in ['aa','bb','aa-bb','dW','subst(Wf,x,-aa)','subst(Wf,x,-bb)','subst(Wf,x,0)'])
    if not nd: continue
    pari('cv=lift(4*bb*(aa-bb)^2)')
    print('P=',pari('P'),' deg',pari('d'),'')
    for pr in pari('idealprimedec(K,3)'):
        e=int(pr[2]); va=pari.nfeltval(pari('K'),pari('lift(aa)'),pr)/e; vb=pari.nfeltval(pari('K'),pari('lift(bb)'),pr)/e
        vc=pari.nfeltval(pari('K'),pari('cv'),pr)
        typ='G?' if (va>=0 and vb>=0) else ('R' if (vb<0 and va>2*vb/3) else '??')
        print(f'   e={e} f={pr[3]} v(a)={va} v(b)={vb} type={typ}  v_P(c)={vc} (v_3(c)={vc/e})')
