allocatemem(8000000000);
default(parisize,"8G");
Q=eval(readstr("poly7_111333_quotient_a2sum.gp")[1]);
print("Q degree ",poldegree(Q));
t0=gettime();
Qc=conj(Q);
N=Q*Qc;
print("norm degree ",poldegree(N)," time ms ",gettime()-t0);
write("norm_quotient_111333.gp", N);
\\ P(y) = sum_j n_{672-j} 343^{672-j} y^j ; roots y=343/s
\\ cluster roots val 1/4 (392), unramified val 3 (280)
P=sum(j=0,672, polcoeff(N,672-j)*343^(672-j)*x^j);
vk=vector(673,j,valuation(polcoeff(P,j-1),7));
print("P coeff valuation min ",vecmin(vk));
vmin=vecmin(vk);
{
for(prec_i=1,3,
  prec=[30,60,120][prec_i];
  M=7^(prec+50);
  Pred=sum(j=0,672, lift(Mod(polcoeff(P,j)/7^vmin,M))*x^j);
  print("prec ",prec," reduced degree ",poldegree(Pred));
  t1=gettime();
  fp=factorpadic(Pred,7,prec);
  print("prec ",prec," factorpadic ms ",gettime()-t1," nfac ",matsize(fp)[1]);
  for(i=1,matsize(fp)[1], h=fp[i,1]; print("  factor deg ",poldegree(h)," exp ",fp[i,2]," vconst ",if(polcoeff(h,0)==0,-1,valuation(polcoeff(h,0),7))); write(Str("clusterfac_prec",prec,"_",i,".gp"),h));
);
}
print("done");
