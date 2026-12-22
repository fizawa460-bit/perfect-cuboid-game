allocatemem(2000000000);
Q=eval(readstr("poly7_111333_a2_regen.gp")[1]);
print("degree ",poldegree(Q));
S=2^300*3^1300*5^900*7^1800;
{
forprime(p=13,200,
  if(p%4!=1,next);
  r=lift(sqrt(Mod(-1,p)));
  Sinv=lift(Mod(S,p)^-1);
  Pp=0;
  for(k=0,672, c=polcoeff(Q,k)*S; Pp=Pp+Mod(real(c)+imag(c)*r,p)*Sinv*x^k);
  F=factormod(Pp,p);
  degs=vector(matsize(F)[1],i,poldegree(F[i,1]));
  print("p=",p," r=",r," factor degrees ",degs);
  if(#degs==1,break);
);
}
