default(parisize,500000000);
mI=readvec("quot28.gp")[1];
print("deg mI ",poldegree(mI));
fa=factorpadic(mI,7,30);
print("factorpadic degs ",[poldegree(f) | f<-fa[,1]]);
\\ e,f via nfinit
nf=nfinit(mI);
pr=idealprimedec(nf,7);
print("primes over 7 (e,f): ",[[p.e,p.f] | p<-pr]);
print("sum ef ",sum(i=1,#pr,pr[i].e*pr[i].f));
ma=readvec("minpoly_a.gp")[1];
print("deg ma ",poldegree(ma));
fa2=factorpadic(ma,7,30);
print("a factorpadic degs ",[poldegree(f) | f<-fa2[,1]]);
nf2=nfinit(ma);
pr2=idealprimedec(nf2,7);
print("a primes over 7 (e,f): ",[[p.e,p.f] | p<-pr2]);
