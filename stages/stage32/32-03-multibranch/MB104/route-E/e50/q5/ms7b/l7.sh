CH=$1; L=$2; OUT=$3
cat > l7.sing <<EOT
ring R=($CH),(x,a,p0,p1,p2,q0,q1,q2,d0,d1,d2,f0,f1,f2,e,z1,z2),dp;
poly Cp=x^3+p2*x^2+p1*x+p0; poly Cq=x^3+q2*x^2+q1*x+q0; poly D=x^3+d2*x^2+d1*x+d0; poly E=x^3+f2*x^2+f1*x+f0;
poly P=a*x*Cp^2; poly Q=Cq^2;
ideal Eq; matrix Cc; int i;
Cc=coeffs(P-Q-a*(x-1)*D^2,x); for(i=1;i<=nrows(Cc);i++){Eq=Eq+Cc[i,1];}
Cc=coeffs(P-($L)*Q-a*(x-e)*E^2,x); for(i=1;i<=nrows(Cc);i++){Eq=Eq+Cc[i,1];}
Eq=Eq+(z1*a*p0*resultant(Cp,diff(Cp,x),x)*resultant(Cq,diff(Cq,x),x)*resultant(x*Cp,Cq,x)-1);
Eq=Eq+(z2*resultant(D,diff(D,x),x)*subst(D,x,1)*resultant(E,diff(E,x),x)*subst(E,x,e)-1);
ring S=($CH),(a,p0,p1,p2,q0,q1,q2,d0,d1,d2,f0,f1,f2,e,z1,z2),dp; ideal Eq=imap(R,Eq); Eq=simplify(Eq,2);
link l=":w $OUT"; write(l,"a,p0,p1,p2,q0,q1,q2,d0,d1,d2,f0,f1,f2,e,z1,z2"); write(l,"$CH");
for(i=1;i<=size(Eq);i++){ if(i<size(Eq)){write(l,string(Eq[i])+",");} else {write(l,string(Eq[i]));} }
close(l); quit;
EOT
Singular -q l7.sing
