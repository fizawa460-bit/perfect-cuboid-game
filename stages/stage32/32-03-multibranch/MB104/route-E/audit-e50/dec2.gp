read("pol112.gp"); print("deg ",poldegree(f));
F=factorpadic(f,7,30); print("Q7 factor degrees: ",vecsort([poldegree(g)|g<-F[,1]]));
K=nfinit([f,[7]]); P=idealprimedec(K,7); print("primes over 7 (e,f): ",vecsort([[pr.e,pr.f]|pr<-P]));
quit
