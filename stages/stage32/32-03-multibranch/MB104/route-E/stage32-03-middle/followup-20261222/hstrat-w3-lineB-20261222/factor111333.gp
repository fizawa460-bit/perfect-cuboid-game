P=read("/root/w2-stagec-20261220/gate672/poly7_111333_quotient_a2sum.gp");
C=Vec(P);
print("degree ",poldegree(P));
{
forprime(ell=13,500,
 if(ell%4==1,
  a=lift(sqrt(Mod(-1,ell)));
  v=vector(#C,j,lift(Mod(real(C[j]),ell)+a*Mod(imag(C[j]),ell)));
  Q=Pol(v);
  if(poldegree(Q)!=336,print(ell," degdrop"),
   if(poldegree(gcd(Mod(Q,ell),Mod(deriv(Q),ell)))>0,print(ell," inseparable"),
    F=factormod(Q,ell);
    degs=vecsort(apply(z->poldegree(z),Vec(F[,1])),,4);
    print(ell," a=",a," degs=",degs);
   );
  );
 );
);
}
quit;
