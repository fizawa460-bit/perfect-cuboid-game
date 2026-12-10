CH=$1; A=$2; B=$3; OUT=$4
cat > v5.sing <<EOT
ring R=($CH),(x,c0,c1,c2,u,t0,t1,t2,y,d0,d1,d2,z1,z2,z3),dp;
proc lcx(poly f) { matrix Cc=coeffs(f,x); return(Cc[nrows(Cc),1]); }
proc degx(poly f) { if(f==0){return(-1);} return(deg(f,intvec(1,0:14))); }
proc quom(poly f, poly g) { int dg=degx(g); poly qq=0; poly t; while(degx(f)>=dg) { t=lcx(f)*x^(degx(f)-dg); qq=qq+t; f=f-t*g; } return(qq); }
proc remm(poly f, poly g) { int dg=degx(g); while(degx(f)>=dg) { f=f-lcx(f)*x^(degx(f)-dg)*g; } return(f); }
poly C3=x^3+c2*x^2+c1*x+c0; poly T3=x^3+t2*x^2+t1*x+t0; poly D3=x^3+d2*x^2+d1*x+d0;
poly P=x*C3^2; poly Q=(x-u)^2*T3;
poly W=diff(P,x)*Q-P*diff(Q,x); poly Rr=quom(W,C3*(x-u)); Rr=Rr/lcx(Rr);
poly R6=quom(Rr,x-y); poly E3=quom(R6,D3);
ideal Eq; matrix Cc; int i;
Eq=Eq+subst(Rr,x,y)+subst(P-Q,x,y);
Cc=coeffs(remm(R6,D3),x); for(i=1;i<=nrows(Cc);i++){Eq=Eq+Cc[i,1];}
Cc=coeffs(remm(P-($A)*Q,D3),x); for(i=1;i<=nrows(Cc);i++){Eq=Eq+Cc[i,1];}
Cc=coeffs(remm(P-($B)*Q,E3),x); for(i=1;i<=nrows(Cc);i++){Eq=Eq+Cc[i,1];}
Eq=Eq+(z1*c0*u*resultant(C3,diff(C3,x),x)*resultant(T3,diff(T3,x),x)*subst(T3,x,u)-1);
Eq=Eq+(z2*resultant(x*C3,(x-u)*T3,x)-1);
Eq=Eq+(z3*subst(R6,x,y)*resultant(D3,diff(D3,x),x)*resultant(E3,diff(E3,x),x)-1);
ring S=($CH),(c0,c1,c2,u,t0,t1,t2,y,d0,d1,d2,z1,z2,z3),dp; ideal Eq=imap(R,Eq); Eq=simplify(Eq,2);
link l=":w $OUT"; write(l,"c0,c1,c2,u,t0,t1,t2,y,d0,d1,d2,z1,z2,z3"); write(l,"$CH");
for(i=1;i<=size(Eq);i++){ if(i<size(Eq)){write(l,string(Eq[i])+",");} else {write(l,string(Eq[i]));} }
close(l); print(size(Eq)); quit;
EOT
timeout 900 Singular -q v5.sing
