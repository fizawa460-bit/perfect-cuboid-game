L=$1
sed "s/poly L=2;/poly L=$L;/" baseb.sing | sed 's/ring R=(65521),(x,r,c0,c1,c2,b,m,n,z),dp;/ring R=(65521),(x,r,c0,c1,c2,b,m,n,z1,z2,z3,z4),dp;/' > m$L.sing
cat >> m$L.sing <<EOT
Cc=coeffs(remm(P-L*Q,E),x); for(k=1;k<=nrows(Cc);k++){Eq=Eq+Cc[k,1];}
Cc=coeffs(remm(P-Q,M),x); for(k=1;k<=nrows(Cc);k++){Eq=Eq+Cc[k,1];}
Eq=Eq+(z1*r*b*(r-b)*c0*resultant(C,diff(C,x),x)*resultant(C,x-b,x)*(m^2-4*n)-1);
Eq=Eq+(z2*resultant(C,M,x)*resultant(E,M,x)-1);
Eq=Eq+(z3*resultant(E,diff(E,x),x)-1);
Eq=Eq+(z4*resultant(E,C,x)-1);
Eq=simplify(Eq,2);
link l=":w big$L.ms";
write(l,"r,c0,c1,c2,b,m,n,z1,z2,z3,z4"); write(l,"65521");
int i; for(i=1;i<=size(Eq);i++){ if(i<size(Eq)){write(l,string(Eq[i])+",");} else {write(l,string(Eq[i]));} }
close(l); print(size(Eq)); quit;
EOT
Singular -q m$L.sing
