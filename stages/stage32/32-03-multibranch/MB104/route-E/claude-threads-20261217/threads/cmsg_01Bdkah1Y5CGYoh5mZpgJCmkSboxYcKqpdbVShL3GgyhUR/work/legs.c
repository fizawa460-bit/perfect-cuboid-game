// Independent F_l enumeration of legs f=xN^2/D^2 (p=2m+1), N,D monic deg m.
// mode 0: all legs (p=5 only practical): count by label, check tau maps class to class, count tau-fixed.
// mode 1: symmetric legs only via D = x^m N(lam/x)/N(0), N(0)^4=lam^(p-2).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long L; static L Q;
static L md(L a){a%=Q;return a<0?a+Q:a;}
static L pw(L a,L e){L r=1;a=md(a);while(e){if(e&1)r=r*a%Q;a=a*a%Q;e>>=1;}return r;}
static L iv(L a){return pw(a,Q-2);}
static int dg(L*a,int n){while(n>=0&&a[n]==0)n--;return n;}
static int gcdp(L*a0,int da,L*b0,int db,L*g){L a[40]={0},b[40]={0};memcpy(a,a0,8*(da+1));memcpy(b,b0,8*(db+1));da=dg(a,da);db=dg(b,db);
 while(db>=0){L ib=iv(b[db]);while(da>=db){L c=a[da]*ib%Q;for(int j=0;j<=db;j++)a[da-db+j]=md(a[da-db+j]-c*b[j]);da=dg(a,da-1);}
  L t[40];memcpy(t,a,320);memcpy(a,b,320);memcpy(b,t,320);int x=da;da=db;db=x;}
 if(da<0)return -1;L ia=iv(a[da]);for(int j=0;j<=da;j++)g[j]=a[j]*ia%Q;return da;}
static void der(L*a,int d,L*o){for(int j=1;j<=d;j++)o[j-1]=a[j]*j%Q;}
// number of double roots if all roots mult<=2 else -1
static int kv(L*P,int d){L dp[40],g[40],dg2[40],h[40];der(P,d,dp);int e=gcdp(P,d,dp,d-1,g);if(e<0)return -1;if(e==0)return 0;
 der(g,e,dg2);int e2=gcdp(g,e,dg2,e-1,h);if(e2!=0)return -1;
 // check g^2 | P
 L g2[40]={0};for(int i=0;i<=e;i++)for(int j=0;j<=e;j++)g2[i+j]=md(g2[i+j]+g[i]*g[j]);
 L r[40];memcpy(r,P,8*(d+1));int dr=d;while(dr>=2*e){L c=r[dr];for(int j=0;j<=2*e;j++)r[dr-2*e+j]=md(r[dr-2*e+j]-c*g2[j]);dr=dg(r,dr-1);}
 if(dr>=0)return -1;return e;}
static void mul(L*a,int da,L*b,int db,L*o){memset(o,0,8*(da+db+1));for(int i=0;i<=da;i++)for(int j=0;j<=db;j++)o[i+j]=md(o[i+j]+a[i]*b[j]);}
int m,p;L I;
// label of leg (N,D coeff arrays low->high, monic deg m). returns 1 if valid leg, fills k[4] for y=1,-1,I,-I
static int label(L*N,L*D,int*k){ if(N[0]==0||D[0]==0)return 0;
 L g[40];if(gcdp(N,m,D,m,g)!=0)return 0; if(kv(N,m)!=0||kv(D,m)!=0)return 0;
 L N2[40],D2[40],xN2[40];mul(N,m,N,m,N2);mul(D,m,D,m,D2);xN2[0]=0;for(int j=0;j<=2*m;j++)xN2[j+1]=N2[j];
 L ys[4]={1,Q-1,I,Q-I};int s=0;
 for(int t=0;t<4;t++){L P[40];for(int j=0;j<=p;j++)P[j]=md(xN2[j]-(j<=2*m?ys[t]*D2[j]:0));int kk=kv(P,p);if(kk<0)return 0;k[t]=kk;s+=kk;}
 return s==2*m;}
// tau(N,D): lam=(D0/N0)^2; N'= x^m D(lam/x)/D(0) ; D' = x^m N(lam/x)/N(0)   [psi(y)=1/y]
static void tau(L*N,L*D,L*N2,L*D2){L lam=pw(D[0]*iv(N[0])%Q,2);L lp[40];lp[0]=1;for(int j=1;j<=m;j++)lp[j]=lp[j-1]*lam%Q;
 L iD=iv(D[0]),iN=iv(N[0]);for(int j=0;j<=m;j++){N2[m-j]=D[j]*lp[j]%Q*iD%Q;D2[m-j]=N[j]*lp[j]%Q*iN%Q;}}
int main(int ac,char**av){p=atoi(av[1]);Q=atol(av[2]);int mode=atoi(av[3]);m=(p-1)/2;
 I=-1;for(L x=2;x<Q;x++)if(x*x%Q==Q-1){I=x;break;} if(I<0){printf("l not 1 mod 4\n");return 0;}
 static long cnt[20][20][20][20],fix[20][20][20][20];long bad=0;
 if(mode==0){ L N[20],D[20];long tot=1;for(int j=0;j<2*m;j++)tot*=Q;
  for(long it=0;it<tot;it++){long v=it;for(int j=0;j<m;j++){N[j]=v%Q;v/=Q;}N[m]=1;for(int j=0;j<m;j++){D[j]=v%Q;v/=Q;}D[m]=1;
   int k[4];if(!label(N,D,k))continue;cnt[k[0]][k[1]][k[2]][k[3]]++;
   L N2[20],D2[20];tau(N,D,N2,D2);int k2[4];
   if(!label(N2,D2,k2)||k2[0]!=k[0]||k2[1]!=k[1]||k2[2]!=k[3]||k2[3]!=k[2]){bad++;continue;}
   int same=1;for(int j=0;j<=m;j++)if(N2[j]!=N[j]||D2[j]!=D[j])same=0;
   // tau involution check
   L N3[20],D3[20];tau(N2,D2,N3,D3);for(int j=0;j<=m;j++)if(N3[j]!=N[j]||D3[j]!=D[j])bad+=1000000;
   if(same)fix[k[0]][k[1]][k[2]][k[3]]++;}
 } else {
  L N[20],D[20];long tot=1;for(int j=0;j<m-1;j++)tot*=Q;
  for(L lam=1;lam<Q;lam++){L tg=pw(lam,p-2);
   for(L n0=1;n0<Q;n0++){if(pw(n0,4)!=tg)continue;
    for(long it=0;it<tot;it++){long v=it;N[0]=n0;for(int j=1;j<m;j++){N[j]=v%Q;v/=Q;}N[m]=1;
     L lp=1;for(int j=0;j<=m;j++){D[m-j]=N[j]*lp%Q*iv(n0)%Q;lp=lp*lam%Q;}
     int k[4];if(!label(N,D,k))continue;
     L N2[20],D2[20];tau(N,D,N2,D2);int same=1;for(int j=0;j<=m;j++)if(N2[j]!=N[j]||D2[j]!=D[j])same=0;
     if(!same){bad++;continue;}
     fix[k[0]][k[1]][k[2]][k[3]]++;}}}
 }
 printf("p=%d l=%ld bad=%ld\n",p,Q,bad);
 for(int a=0;a<=p;a++)for(int b=0;b<=p;b++)for(int c=0;c<=p;c++)for(int d=0;d<=p;d++)if(cnt[a][b][c][d]||fix[a][b][c][d])
   printf(" %d%d%d%d all=%ld fix=%ld\n",a,b,c,d,cnt[a][b][c][d],fix[a][b][c][d]);
 return 0;}
