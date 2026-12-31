/* quad-precision star periods (same integrand and branches as audit-20261231/starpy.py sp()).
   stdin: 6 points z (re im), d (re im), R1, R2, m0 (re im), tol ; points are in the cover's coordinate, mobL applied here.
   stdout: per j: yend(re im) I1(re im) I2(re im) */
#include <stdio.h>
#include <stdlib.h>
#include <quadmath.h>
typedef __float128 R; typedef __complex128 C;
#define NG 24
static R xg[NG],wg[NG]; static long ncall=0;
static void gl_init(){ for(int i=0;i<NG;i++){ R x=cosq(M_PIq*(i+0.75Q)/(NG+0.5Q)); for(int it=0;it<100;it++){ R p0=1,p1=x; for(int k=2;k<=NG;k++){ R p2=((2*k-1)*x*p1-(k-1)*p0)/k; p0=p1; p1=p2; } R dp=NG*(x*p1-p0)/(x*x-1); R dx=p1/dp; x-=dx; if(fabsq(dx)<1e-33Q) break; } R p0=1,p1=x; for(int k=2;k<=NG;k++){ R p2=((2*k-1)*x*p1-(k-1)*p0)/k; p0=p1; p1=p2; } R dp=NG*(x*p1-p0)/(x*x-1); xg[i]=x; wg[i]=2/((1-x*x)*dp*dp);} }
static C A,Cc,D,G[5],S0,SC;
static void f(R u,C*o){ C den=S0; for(int k=0;k<5;k++) den*=csqrtq(1+G[k]*u*u); o[0]=2*SC*(A+Cc*u*u-D)/den; o[1]=2*SC/den; }
static void gl(R a,R b,C*o){ R h=(b-a)/2,mid=(a+b)/2; o[0]=o[1]=0; for(int i=0;i<NG;i++){ C v[2]; f(mid+h*xg[i],v); o[0]+=wg[i]*v[0]; o[1]+=wg[i]*v[1]; } o[0]*=h; o[1]*=h; ncall++; }
static void adapt(R a,R b,C*whole,R tol,int depth,C*o){
  R m=(a+b)/2; C l[2],r[2]; gl(a,m,l); gl(m,b,r);
  R e=cabsq(l[0]+r[0]-whole[0])+cabsq(l[1]+r[1]-whole[1]);
  if(e<tol || depth>80){ o[0]=l[0]+r[0]; o[1]=l[1]+r[1]; return; }
  C o1[2],o2[2]; adapt(a,m,l,tol/2,depth+1,o1); adapt(m,b,r,tol/2,depth+1,o2); o[0]=o1[0]+o2[0]; o[1]=o1[1]+o2[1];
}
static void rd(C*z){ char a[80],b[80]; if(scanf("%79s %79s",a,b)!=2) exit(1); __real__ *z=strtoflt128(a,NULL); __imag__ *z=strtoflt128(b,NULL); }
static void pr(C z){ char a[64],b[64]; quadmath_snprintf(a,64,"%.32Qe",crealq(z)); quadmath_snprintf(b,64,"%.32Qe",cimagq(z)); printf("%s %s ",a,b); }
int main(){ gl_init(); C z[6],d,R1,R2,m0; for(int i=0;i<6;i++) rd(&z[i]); rd(&d); rd(&R1); rd(&R2); rd(&m0); char t[80]; scanf("%79s",t); R tol=strtoflt128(t,NULL);
  C W[6]; for(int i=0;i<6;i++) W[i]=(z[i]-R1)/(z[i]-R2); D=(d-R1)/(d-R2);
  for(int i=0;i<6;i++) pr(W[i]); pr(D); printf("\n");
  for(int j=0;j<6;j++){ A=W[j]; Cc=m0-A; int k=0; S0=1; for(int l=0;l<6;l++) if(l!=j){ G[k++]=Cc/(A-W[l]); S0*=(A-W[l]); } S0=csqrtq(S0); SC=csqrtq(Cc);
    C whole[2],o[2]; gl(0,1,whole); adapt(0,1,whole,tol,0,o);
    C yend=SC*S0; for(int l=0;l<5;l++) yend*=csqrtq(1+G[l]); pr(yend); pr(o[0]); pr(o[1]); printf("\n"); }
  fprintf(stderr,"calls %ld\n",ncall); return 0; }
