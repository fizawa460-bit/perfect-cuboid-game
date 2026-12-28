default(parisizemax, 2000000000);
E=ellinit([0,1+I,0,I,0]); print("j = ", E.j);
P=subst(polmodular(11),y,128); print("deg ", poldegree(P), "  squarefree ", poldegree(gcd(P,P'))==0);
print("factor over Q: ", apply(poldegree, factor(P)[,1]~));
K=nfinit(t^2+1); F=nffactor(K, subst(P,x,x)); print("factor over Q(i): ", apply(poldegree, F[,1]~));

