# usage: g112.sh CHAR LAMBDA out.ms
CH=$1; L=$2; OUT=$3
cat > t.sing <<EOT
ring R=($CH),(x,a,b,c,k,s0,s1,s2,h,y,z1,z2,z3),dp;
poly Q=x^2*(x-1); poly P=k*(x-a)^4*(x-b)^2*(x-c); poly C3=x^3+s2*x^2+s1*x+s0;
poly D=P-Q-k*C3^2*(x-h);
ideal Eq; matrix Cc=coeffs(D,x); int i; for(i=1;i<=nrows(Cc);i++){Eq=Eq+Cc[i,1];}
poly F=P-($L)*Q; Eq=Eq+subst(F,x,y)+subst(diff(F,x),x,y);
Eq=Eq+(z1*k*a*b*c*(a-1)*(b-1)*(c-1)*(a-b)*(a-c)*(b-c)-1);
Eq=Eq+(z2*resultant(C3,diff(C3,x),x)*subst(C3,x,h)-1);
Eq=Eq+(z3*subst(Q,x,y)-1);
ring S=($CH),(a,c,b,k,s0,s1,s2,h,y,z1,z2,z3),dp; ideal Eq=imap(R,Eq); Eq=simplify(Eq,2);
link l=":w $OUT"; write(l,"a,c,b,k,s0,s1,s2,h,y,z1,z2,z3"); write(l,"$CH");
for(i=1;i<=size(Eq);i++){ if(i<size(Eq)){write(l,string(Eq[i])+",");} else {write(l,string(Eq[i]));} }
close(l); quit;
EOT
Singular -q t.sing
