allocatemem(2000000000);
Q=eval(readstr("poly7_111333_quotient_a2sum.gp")[1]);
D0=2^75*3^325*5^225;
D=D0*7^450;
{
for(j=0,49,
  k=4*j;
  c=polcoeff(Q,k);
  v=valuation(norm(c),7)/2;
  num=c*D;
  a=real(num); b=imag(num);
  va=if(a==0,9999,valuation(a,7));
  vb=if(b==0,9999,valuation(b,7));
  m=min(va,vb);
  unit_a=lift(Mod(a/7^m,7));
  unit_b=lift(Mod(b/7^m,7));
  invD0=lift(Mod(D0,7)^-1);
  print(j," k=",k," v=",v," expected=",539-11*j," m=",m," unit=",lift(Mod(unit_a*invD0,7)),"+",lift(Mod(unit_b*invD0,7)),"i");
);
}
