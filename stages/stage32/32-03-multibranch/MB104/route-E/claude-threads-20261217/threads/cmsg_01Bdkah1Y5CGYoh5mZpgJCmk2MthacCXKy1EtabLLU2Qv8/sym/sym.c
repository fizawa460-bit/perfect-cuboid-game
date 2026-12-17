// symmetric legs f=xN^2/D^2, D = x^m N(lam/x)/N(0), N(0)^4 = lam^(2m-1); count labels (k1,k-1,ki) with ki=k-i
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int Q;
static long md(long a){a%=Q;return a<0?a+Q:a;}
static long pw(long a,long e){long r=1;a=md(a);while(e){if(e&1)r=r*a%Q;a=a*a%Q;e>>=1;}return r;}
static long inv(long a){return pw(a,Q-2);}
static int deg(long*a,int n){while(n>=0&&a[n]==0)n--;return n;}
// gcd of a (deg da) and b (deg db), result in g, returns degree (monic)
static int pgcd(long*a0,int da,long*b0,int db,long*g){long a[32],b[32];memcpy(a,a0,sizeof(long)*(da+1));memcpy(b,b0,sizeof(long)*(db+1));
 da=deg(a,da);db=deg(b,db);
 while(db>=0){ long ib=inv(b[db]);
   while(da>=db){ long c=a[da]*ib%Q; for(int j=0;j<=db;j++) a[da-db+j]=md(a[da-db+j]-c*b[j]); da=deg(a,da-1);}
   long t[32];memcpy(t,a,sizeof(long)*32);memcpy(a,b,sizeof(long)*32);memcpy(b,t,sizeof(long)*32);int td=da;da=db;db=td;}
 if(da<0)return -1; long ia=inv(a[da]); for(int j=0;j<=da;j++)g[j]=a[j]*ia%Q; return da;}
static int sqfree(long*a,int d){long dv[32],g[32];for(int j=1;j<=d;j++)dv[j-1]=a[j]*j%Q;return pgcd(a,d,dv,d-1,g)==0;}
// returns k (deg of double part) or -1 if bad
static int kval(long*P,int d){long dv[32],g[32];for(int j=1;j<=d;j++)dv[j-1]=P[j]*j%Q;int dg=pgcd(P,d,dv,d-1,g);if(dg<0)return -1;if(dg==0)return 0;
 if(!sqfree(g,dg))return -1;
 // check g^2 | P
 long g2[32]={0};for(int a=0;a<=dg;a++)for(int b=0;b<=dg;b++)g2[a+b]=(g2[a+b]+g[a]*g[b])%Q;
 long r[32];memcpy(r,P,sizeof(long)*(d+1));int dr=d;int d2=2*dg;
 while(dr>=d2){long c=r[dr];for(int j=0;j<=d2;j++)r[dr-d2+j]=md(r[dr-d2+j]-c*g2[j]);dr=deg(r,dr-1);}
 if(dr>=0)return -1;return dg;}
int main(int ac,char**av){int p=atoi(av[1]);Q=atoi(av[2]);int st=ac>3?atoi(av[3]):0,sp=ac>4?atoi(av[4]):1;int m=(p-1)/2;
 long I=-1;for(long x=2;x<Q;x++)if(x*x%Q==Q-1){I=x;break;}
 static long cnt[16][16][16];long tot=1;for(int j=1;j<m;j++)tot*=Q;
 long cs[3]={1,Q-1,I};
 for(long lam=1;lam<Q;lam++){ if(pw(lam,(Q-1)/4)!=1)continue; long tgt=pw(lam,2*m-1);
  for(long n0=1;n0<Q;n0++){ if(pw(n0,4)!=tgt)continue;
   for(long t=st;t<tot;t+=sp){ long N[16],D[16];long tt=t;N[0]=n0;N[m]=1;for(int j=1;j<m;j++){N[j]=tt%Q;tt/=Q;}
     // D[m-j] = N[j]*lam^j / n0
     long in0=inv(n0);long lp=1;for(int j=0;j<=m;j++){D[m-j]=N[j]*lp%Q*in0%Q;lp=lp*lam%Q;}
     if(!sqfree(N,m)||!sqfree(D,m))continue; {long g[32];if(pgcd(N,m,D,m,g)!=0)continue;}
     long N2[32]={0},D2[32]={0};for(int a=0;a<=m;a++)for(int b=0;b<=m;b++){N2[a+b]=(N2[a+b]+N[a]*N[b])%Q;D2[a+b]=(D2[a+b]+D[a]*D[b])%Q;}
     int k[3],ok=1,s=0;
     for(int c=0;c<3&&ok;c++){long P[32];P[0]=md(-cs[c]*D2[0]);for(int j=1;j<=2*m+1;j++)P[j]=md((j-1<=2*m?N2[j-1]:0)-(j<=2*m?cs[c]*D2[j]:0));
       k[c]=kval(P,2*m+1);if(k[c]<0)ok=0;else s+=k[c]*(c==2?2:1);}
     if(ok&&s==2*m)cnt[k[0]][k[1]][k[2]]++;}}}
 for(int a=0;a<16;a++)for(int b=0;b<16;b++)for(int c=0;c<16;c++)if(cnt[a][b][c])printf("%d%d%d%d %ld\n",a,b,c,c,cnt[a][b][c]);}
