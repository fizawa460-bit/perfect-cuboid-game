\\ 111333 W3 premise check (2026-12-22, line A next step), gp on home PC.
\\ Quotient polynomial (degree 336, over Q(i)) regenerated 2026-12-20,
\\ stored only on home PC.  Omega=336, d=2.
\\ Jordan criterion used in the W3 records: transitive (irreducible over
\\ Q(i)) plus a prime cycle length r with |Omega|/2 < r <= |Omega|-3
\\ gives G_Omega >= A_336, hence primitive and non-regular.
\\ Cycle types are read from factor degrees mod prime ideals above
\\ ell = 1 (mod 4), I -> a with a^2=-1 mod ell, separable + no degree drop.
default(parisizemax, 4000000000);
Q=readvec("/root/w2-stagec-20261220/gate672/poly7_111333_quotient_a2sum.gp")[1];
print("degree=", poldegree(Q));
facQi=factor(Q,I);
print("factor over Q(i) degrees: ", apply(v->poldegree(v), facQi[,1]~));
forprime(ell=13,500, if(ell%4!=1, next); for(a=1,ell-1, if((a*a+1)%ell!=0, next); Qm=0; for(k=0,336, c=polcoeff(Q,k); Qm=Qm+Mod(real(c)+a*imag(c),ell)*x^k; ); if(poldegree(Qm)!=336, next); if(poldegree(gcd(Qm,deriv(Qm)))!=0, next); fac=factor(Qm); degs=vecsort(apply(v->poldegree(v), fac[,1]~)); print("ell=",ell," a=",a," factor degrees=",degs); ); );
