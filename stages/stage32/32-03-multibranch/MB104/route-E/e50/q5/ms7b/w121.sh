CH=$1; A=$2; B=$3; OUT=$4; DISC=${5:-1}
cat > w5.sing <<EOT
ring R=($CH),(x,c0,c1,c2,q0,q1,t0,t1,y,z1,z2,z3,z4),dp;
proc lcx(poly f) { matrix Cc=coeffs(f,x); return(Cc[nrows(Cc),1]); }
proc degx(poly f) { if(f==0){return(-1);} return(deg(f,intvec(1,0:12))); }
proc quom(poly f, poly g) { int dg=degx(g); poly qq=0; poly t; while(degx(f)>=dg) { t=lcx(f)*x^(degx(f)-dg); qq=qq+t; f=f-t*g; } return(qq); }
proc remm(poly f, poly g) { int dg=degx(g); while(degx(f)>=dg) { f=f-lcx(f)*x^(degx(f)-dg)*g; } return(f); }
poly C3=x^3+c2*x^2+c1*x+c0; poly qq=x^2+q1*x+q0; poly tt=x^2+t1*x+t0;
poly P=x*C3^2; poly Q=qq^2*tt;
poly W=diff(P,x)*Q-P*diff(Q,x); poly Rr=quom(W,C3*qq);
poly R6=quom(Rr,x-y);
ideal Eq; matrix Cc; int i;
Eq=Eq+subst(Rr,x,y)+subst(P-Q,x,y);
Cc=coeffs(remm((P-($A)*Q)*(P-($B)*Q),R6),x); for(i=1;i<=nrows(Cc);i++){Eq=Eq+Cc[i,1];}
Eq=Eq+(z1*c0*resultant(C3,diff(C3,x),x)*(q1^2-4*q0)*(t1^2-4*t0)-1);
Eq=Eq+(z2*resultant(qq,tt,x)*resultant(x*C3,qq*tt,x)-1);
Eq=Eq+(z3*subst(R6,x,y)-1);
if($DISC){ Eq=Eq+(z4*resultant(R6,diff(R6,x),x)-1); }
ring S=($CH),(c0,c1,c2,q0,q1,t0,t1,y,z1,z2,z3,z4),dp; ideal Eq=imap(R,Eq); Eq=simplify(Eq,2);
link l=":w $OUT"; if($DISC){write(l,"c0,c1,c2,q0,q1,t0,t1,y,z1,z2,z3,z4");} else {write(l,"c0,c1,c2,q0,q1,t0,t1,y,z1,z2,z3");} write(l,"$CH");
for(i=1;i<=size(Eq);i++){ if(i<size(Eq)){write(l,string(Eq[i])+",");} else {write(l,string(Eq[i]));} }
close(l); print(size(Eq)); quit;
EOT
timeout 600 Singular -q w5.sing
