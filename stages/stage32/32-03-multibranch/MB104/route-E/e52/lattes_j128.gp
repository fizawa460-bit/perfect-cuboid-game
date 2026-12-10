\\ E52: r=4 (Lattes) slice. j of 4-subsets of B and irreducibility of E[p] over Q(i).
cr(a,b,c,d)=((c-a)*(d-b))/((b-a)*(d-c));
jl(l)=256*(l^2-l+1)^3/(l^2*(l-1)^2);
print("equator {1,-1,i,-i}: j=", jl(cr(1,-1,I,-I)));
print("minus{0,1}: {oo->,-1,I,-I}: j=", jl((-I-(-1))/(I-(-1))));
print("minus{0,I}: {1,-1,-I,oo}: j=", jl((-I-1)/(-1-1)));
E=ellinit(ellfromj(128)); print("E=",E[1..5]," N=",ellglobalred(E)[1]);
print("rational isogenies over Q (ellisomat degrees): ", ellisomat(E)[2]);
\\ irreducibility test over Q(i): find a prime l whose Frobenius in G_{Q(i)} has char poly irreducible mod p
irrQi(p)={forprime(l=3,5000,if(l==p,next);if(ellglobalred(E)[1]%l==0,next);a=ellap(E,l);
  if(l%4==1,f=x^2-a*x+l,f=x^2-(a^2-2*l)*x+l^2);
  if(polisirreducible(Mod(1,p)*f),return(l)));0}
bad=List();forprime(p=3,1000,w=irrQi(p);if(w==0,listput(bad,p)));
print("p in [3,1000] where E[p] not shown irreducible over Q(i): ",bad);
\\ X0(13): j = (t^2+5t+13)(t^4+7t^3+20t^2+19t+1)^3/t
P13=(t^2+5*t+13)*(t^4+7*t^3+20*t^2+19*t+1)^3-128*t;
print("X0(13) t with j=128 over Q(i): ", nfroots(nfinit(y^2+1),subst(P13,t,x)));
