allocatemem(8000000000);
default(parisize,"8G");
Q=eval(readstr("poly7_111333_quotient_a2sum.gp")[1]);
phi1=x^4-4*7^11;
R=polresultant(Q,phi1);
print("Res valuation v7 = ",valuation(norm(R),7)/2);
print("expected 2160 = 196*540/49");
\\ phi1 expansion endpoint coefficients
c0=divrem(Q,phi1)[2];
print("c0 degree ",poldegree(c0));
{
for(k=0,poldegree(c0), a=polcoeff(c0,k); print("c0 k=",k," v7=",valuation(norm(a),7)/2," 4v1=",4*valuation(norm(a),7)/2+11*k));
}
\\ coefficient of phi1^49: divide repeatedly
Rr=Q;
{
for(j=0,49, qr=divrem(Rr,phi1); if(j==49,c49=qr[2]); Rr=qr[1]);
}
print("c49 degree ",poldegree(c49));
{
for(k=0,poldegree(c49), a=polcoeff(c49,k); print("c49 k=",k," v7=",valuation(norm(a),7)/2," 4v1=",4*valuation(norm(a),7)/2+11*k));
}
