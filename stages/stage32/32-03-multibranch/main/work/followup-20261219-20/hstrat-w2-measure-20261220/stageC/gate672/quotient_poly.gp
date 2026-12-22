allocatemem(4000000000);
default(realprecision,4500);
P=eval(readstr("quotient_a2sum_coeffs.gp")[1]);
print("degree ",poldegree(P));
D=2^75*3^325*5^225*7^450;
coeffs=Vec(P);
worst=0; maxdig=0; Q=0;
{
for(i=1,#coeffs, c=coeffs[i]*D; cr=round(real(c)); ci=round(imag(c)); r=abs(c-(cr+ci*I)); if(r>worst,worst=r); d=max(#Str(abs(cr)),#Str(abs(ci))); if(d>maxdig,maxdig=d); Q=Q+(cr+ci*I)/D*x^(#coeffs-i));
}
printf("worst residual log10 %.6f max digits %d\n",log(worst)/log(10),maxdig);
write("poly7_111333_quotient_a2sum.gp", Q);
print("Newton points (k, v7):");
{
for(k=0,336, c=polcoeff(Q,k); v=if(c==0,9999,valuation(norm(c),7)/2); print(k," ",v));
}
