// periods of dt/y, t dt/y of y^2=prod_{6}(t-w) over cycles around consecutive pairs of a chain; __float128.
// input: 12 numbers (re im of 6 points, already ordered as chain). output: real 4x4 det and 4 coefficients.
#include <quadmath.h>
#include <stdio.h>
#include <stdlib.h>
typedef __float128 R; typedef __complex128 C;
#define NG 24
static R xg[NG],wg[NG];
static void gl(){ for(int i=0;i<NG;i++){ R x=cosq(M_PIq*(i+0.75Q)/(NG+0.5Q)); for(int it=0;it<100;it++){ R p0=1,p1=x; for(int k=2;k<=NG;k++){R p2=((2*k-1)*x*p1-(k-1)*p0)/k;p0=p1;p1=p2;} R dp=NG*(x*p1-p0)/(x*x-1); R dx=p1/dp; x-=dx; if(fabsq(dx)<1e-34Q)break;} R p0=1,p1=x; for(int k=2;k<=NG;k++){R p2=((2*k-1)*x*p1-(k-1)*p0)/k;p0=p1;p1=p2;} R dp=NG*(x*p1-p0)/(x*x-1); xg[i]=x; wg[i]=2/((1-x*x)*dp*dp);} }
static C A,H,O[4],CO[4]; static int K;
static C f(R th){ C t=A+H*(1-cosq(th)); C s=1; for(int j=0;j<4;j++) s*=csqrtq((t-O[j])/(A-O[j]))*CO[j]; C r=1/s; return K? r*t : r; }
static C glint(R a,R b){ C s=0; R m=(a+b)/2,h=(b-a)/2; for(int i=0;i<NG;i++) s+=wg[i]*f(m+h*xg[i]); return s*h; }
static int depth_max=0;
static R GS=1; static C adapt(R a,R b,C whole,int d){ R m=(a+b)/2; C l=glint(a,m),r=glint(m,b); if(d>48 || cabsq(l+r-whole)<=1e-31Q*GS) return l+r; if(d>depth_max)depth_max=d; return adapt(a,m,l,d+1)+adapt(m,b,r,d+1); }
static C seg(C a,C b,C *oth,int k){ A=a; H=(b-a)/2; K=k; for(int j=0;j<4;j++){O[j]=oth[j]; CO[j]=csqrtq(a-oth[j]);} GS=cabsq(glint(0,M_PIq))+cabsq(f(M_PIq/2)); C s=0; int n=16; for(int i=0;i<n;i++){R x0=M_PIq*i/n,x1=M_PIq*(i+1)/n; s+=adapt(x0,x1,glint(x0,x1),0);} return s; }
static void pr(R x){char b[64];quadmath_snprintf(b,64,"%.33Qe",x);printf("%s ",b);}
int main(){ gl(); char s1[80],s2[80]; C w[6]; for(int i=0;i<6;i++){ if(scanf("%79s %79s",s1,s2)!=2) return 1; w[i]=strtoflt128(s1,0)+strtoflt128(s2,0)*1.0Qi; }
 C P[4][2]; for(int j=0;j<4;j++){ C oth[4]; int m=0; for(int i=0;i<6;i++) if(i!=j&&i!=j+1) oth[m++]=w[i]; for(int k=0;k<2;k++) P[j][k]=seg(w[j],w[j+1],oth,k); }
 // real 4x4 determinant
 R M[4][4]; for(int j=0;j<4;j++){M[0][j]=crealq(P[j][0]);M[1][j]=cimagq(P[j][0]);M[2][j]=crealq(P[j][1]);M[3][j]=cimagq(P[j][1]);}
 R det=1; for(int c=0;c<4;c++){int p=c; for(int r=c+1;r<4;r++) if(fabsq(M[r][c])>fabsq(M[p][c]))p=r; if(p!=c){for(int k=0;k<4;k++){R t=M[c][k];M[c][k]=M[p][k];M[p][k]=t;} det=-det;} det*=M[c][c]; for(int r=c+1;r<4;r++){R q=M[r][c]/M[c][c]; for(int k=c;k<4;k++) M[r][k]-=q*M[c][k];}}
 R sc=0; for(int j=0;j<4;j++) sc+=cabsq(P[j][0])*cabsq(P[j][1]); pr(det/sc); printf("\n");
 C a11=P[0][0],a12=P[1][0],a21=P[0][1],a22=P[1][1],D=a11*a22-a12*a21;
 for(int j=2;j<4;j++){ C x=(P[j][0]*a22-a12*P[j][1])/D, y=(a11*P[j][1]-a21*P[j][0])/D; pr(crealq(x));pr(cimagq(x));pr(crealq(y));pr(cimagq(y)); printf("\n"); }
 fprintf(stderr,"depth %d\n",depth_max); return 0; }
