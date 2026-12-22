allocatemem(8000000000);
default(parisize,"8G");
Q=eval(readstr("poly7_111333_quotient_a2sum.gp")[1]);
phi1=x^4-4*7^11;
print("Q degree ",poldegree(Q));
R=Q; j=0;
{
while(R!=0,
  qr=divrem(R,phi1); c=qr[2]; R=qr[1];
  if(c==0, print("j=",j," c=0"),
    vals=vector(poldegree(c)+1,i,4*valuation(norm(polcoeff(c,i-1)),7)/2+11*(i-1));
    mv=vecmin(vals);
    print("j=",j," 4*v1(c)=",mv," argmin k=",select(k->vals[k+1]==mv,[0..poldegree(c)]))
  );
  j++;
);
}
print("done terms ",j);
