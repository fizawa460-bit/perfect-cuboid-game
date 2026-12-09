import cypari2; pari=cypari2.Pari(); pari.allocatemem(2*10**9)
# independent: solve leg conditions for p=3 via Groebner-free approach: resultant in other order (eliminate a)
pari('N=x+a; D=x+b; W=N*D+2*x*(deriv(N,x)*D-N*deriv(D,x)); F=x^4*N^8-D^8; r=lift(Mod(F,W)); c1=polcoef(r,1,x); c0=polcoef(r,0,x); G=gcd(c1,c0); c1=c1/G; c0=c0/G')
print('W =',pari('W'))
R2=pari('factor(polresultant(c1,c0,a))')
print('factors in b:'); 
for j in range(int(pari.matsize(R2)[0])): print('  ',R2[0][j],'^',R2[1][j])
# check Q(i) leg a=i/3
for s in ['I/3','-I/3']:
    aa=pari(s); 
    g=pari(f'gcd(substpol(subst(c1,a,{s}),b,t),substpol(subst(c0,a,{s}),b,t))')
    print('a=',s,' gcd in b:',g)
    bb=pari.polroots(g)[0] if pari.poldegree(g,'t')>=1 else None
    bb=-pari.polcoef(g,0,'t')/pari.polcoef(g,1,'t')
    f=pari(f'x*(x+{s})^2/(x+({bb}))^2')
    Wf=pari(f'subst(subst(W,a,{s}),b,{bb})')
    rts=pari.polroots(Wf)
    print('  b=',bb,' W=',Wf)
    for z in rts: print('   crit',z,' value',pari.subst(f,'x',z))
