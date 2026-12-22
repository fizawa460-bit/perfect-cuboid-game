default(parisize,200000000);
f21=36947297000885009765625*x^21 - 155178647403717041015625*x^20 + 269895899336242675781250*x^19 - 248405624152404785156250*x^18 + 126681317445025634765625*x^17 - 32818497157531494140625*x^16 + 2511366768904921875000*x^15 + 397101972964640625000*x^14 - 11800995480262968750*x^13 - 4691167626714831250*x^12 - 1297953897753812500*x^11 - 174581640505856700*x^10 - 16297170122796006*x^9 - 1271679181193514*x^8 - 76432978873224*x^7 - 3625076164440*x^6 - 136002746091*x^5 - 3533051205*x^4 - 60835102*x^3 - 827578*x^2 - 6579*x + 27;
print("deg=",poldegree(f21));
fac=factorpadic(f21,5,200);
print("factorpadic degrees=",vector(matsize(fac)[1],i,poldegree(fac[i,1])));
for(i=1,matsize(fac)[1], print(i," deg=",poldegree(fac[i,1])," mult=",fac[i,2]));
for(i=1,matsize(fac)[1],{
  my(g=fac[i,1], d=poldegree(g));
  my(coeffs=vector(d+1,j, lift(polcoeff(g,j-1)) ));
  my(gq=sum(j=0,d, coeffs[j+1]*x^j));
  print("factor ",i," truncated coeffs mod 5^200, leading=",coeffs[d+1]);
  my(nf=nfinit(gq));
  my(pr=idealprimedec(nf,5));
  print("  idealprimedec (e,f)=",vector(length(pr),j,[pr[j].e,pr[j].f]));
});
quit;
