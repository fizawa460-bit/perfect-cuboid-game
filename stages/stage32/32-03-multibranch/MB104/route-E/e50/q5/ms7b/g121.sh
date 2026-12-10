# usage: g121.sh CHAR ALPHA BETA out.ms  (points: 0 (2221), inf (22111), 1 (21^5), alpha,beta (2221))
CH=$1; A=$2; B=$3; OUT=$4
cat > t5.sing <<EOT
ring R=($CH),(x,c0,c1,c2,q0,q1,t0,t1,d0,d1,d2,e2,f0,f1,f2,e3,y,z1,z2,z3,z4),dp;
poly C3=x^3+c2*x^2+c1*x+c0; poly D3=x^3+d2*x^2+d1*x+d0; poly E3=x^3+f2*x^2+f1*x+f0;
poly qq=x^2+q1*x+q0; poly tt=x^2+t1*x+t0;
poly P=x*C3^2; poly Q=qq^2*tt;
ideal Eq; matrix Cc; int i;
Cc=coeffs(P-($A)*Q-(x-e2)*D3^2,x); for(i=1;i<=nrows(Cc);i++){Eq=Eq+Cc[i,1];}
Cc=coeffs(P-($B)*Q-(x-e3)*E3^2,x); for(i=1;i<=nrows(Cc);i++){Eq=Eq+Cc[i,1];}
poly F=P-Q; Eq=Eq+subst(F,x,y)+subst(diff(F,x),x,y);
Eq=Eq+(z1*c0*resultant(C3,diff(C3,x),x)-1);
Eq=Eq+(z2*resultant(D3,diff(D3,x),x)*subst(D3,x,e2)*resultant(E3,diff(E3,x),x)*subst(E3,x,e3)-1);
Eq=Eq+(z3*(q1^2-4*q0)*(t1^2-4*t0)*resultant(qq,tt,x)-1);
Eq=Eq+(z4*resultant(x*C3,qq*tt,x)-1);
ring S=($CH),(c0,c1,c2,q0,q1,t0,t1,d0,d1,d2,e2,f0,f1,f2,e3,y,z1,z2,z3,z4),dp; ideal Eq=imap(R,Eq); Eq=simplify(Eq,2);
link l=":w $OUT"; write(l,"c0,c1,c2,q0,q1,t0,t1,d0,d1,d2,e2,f0,f1,f2,e3,y,z1,z2,z3,z4"); write(l,"$CH");
for(i=1;i<=size(Eq);i++){ if(i<size(Eq)){write(l,string(Eq[i])+",");} else {write(l,string(Eq[i]));} }
close(l); quit;
EOT
Singular -q t5.sing
