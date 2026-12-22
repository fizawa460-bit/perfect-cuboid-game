allocatemem(4000000000);
default(realprecision,4500);
P=eval(readstr("quotient_a2sum_coeffs.gp")[1]);
print("degree ",poldegree(P));
coeffs=Vec(P);
{
for(scale_num=0,8,
  D=2^round(300*scale_num/8)*3^round(1300*scale_num/8)*5^round(900*scale_num/8)*7^round(1800*scale_num/8);
  worst=0; maxdig=0;
  for(i=1,#coeffs, c=coeffs[i]*D; cr=round(real(c)); ci=round(imag(c)); r=abs(c-(cr+ci*I)); if(r>worst,worst=r); d=max(#Str(abs(cr)),#Str(abs(ci))); if(d>maxdig,maxdig=d));
  printf("scale %d/8 worst residual log10 %.6f max digits %d\n",scale_num,if(worst==0,-9999,log(worst)/log(10)),maxdig);
);
}
