#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define Q 5
static int inv5[5]={0,1,3,2,4};
static int deg(const int*a,int d){while(d>=0&&a[d]==0)d--;return d;}
// a mod b in place, returns deg remainder
static int pmod(int*a,int da,const int*b,int db){int iv=inv5[b[db]];
 for(int i=da;i>=db;i--){int c=a[i]*iv%Q;if(c)for(int j=0;j<=db;j++)a[i-db+j]=((a[i-db+j]-c*b[j])%Q+Q)%Q;}
 return deg(a,db-1);}
static int pgcd(const int*x,int dx,const int*y,int dy,int*g){int a[40],b[40],t[40];int da=deg(x,dx),db=deg(y,dy);
 memcpy(a,x,sizeof(int)*(da+1));memcpy(b,y,sizeof(int)*(db>=0?db+1:1));
 if(db<0){memcpy(g,a,sizeof(int)*(da+1));return da;}
 while(1){int dr=pmod(a,da,b,db);if(dr<0){memcpy(g,b,sizeof(int)*(db+1));return db;}
  memcpy(t,b,sizeof(int)*(db+1));memcpy(b,a,sizeof(int)*(dr+1));memcpy(a,t,sizeof(int)*(db+1));da=db;db=dr;}}
static void der(const int*a,int d,int*o){for(int i=1;i<=d;i++)o[i-1]=a[i]*i%Q;}
static int sqfree(const int*a,int d){int dd[40],g[40];if(d<=0)return 1;der(a,d,dd);int de=deg(dd,d-1);if(de<0)return 0;return pgcd(a,d,dd,de,g)==0;}
static int pmul(const int*a,int da,const int*b,int db,int*c){for(int i=0;i<=da+db;i++)c[i]=0;for(int i=0;i<=da;i++)if(a[i])for(int j=0;j<=db;j++)c[i+j]=(c[i+j]+a[i]*b[j])%Q;return da+db;}
// exact division a/b, returns deg quotient, rem check
static int pdiv(const int*a,int da,const int*b,int db,int*q,int*ok){int r[40];memcpy(r,a,sizeof(int)*(da+1));int iv=inv5[b[db]];
 for(int i=da;i>=db;i--){int c=r[i]*iv%Q;q[i-db]=c;if(c)for(int j=0;j<=db;j++)r[i-db+j]=((r[i-db+j]-c*b[j])%Q+Q)%Q;}
 *ok=deg(r,db-1)<0;return da-db;}
int main(int argc,char**argv){int p=atoi(argv[1]);int m=(p-1)/2;
 long tot=1;for(int i=0;i<m;i++)tot*=Q;
 static long cnt[8][8][8][8];memset(cnt,0,sizeof cnt);
 int cs[4]={1,4,3,2}; // labels 1,-1,i,-i at prime (2+i): i=3
 int N[20],D[20],N2[40],D2[40],xN2[40],P[40],Pp[40],g[40],gd[40],qq[40],g2[40];
 for(long a=0;a<tot;a++){long t=a;for(int i=0;i<m;i++){N[i]=t%Q;t/=Q;}N[m]=1;if(!N[0])continue;if(!sqfree(N,m))continue;
  pmul(N,m,N,m,N2);xN2[0]=0;for(int i=0;i<=2*m;i++)xN2[i+1]=N2[i];
  for(long b=0;b<tot;b++){long u=b;for(int i=0;i<m;i++){D[i]=u%Q;u/=Q;}D[m]=1;if(!D[0])continue;
   if(!sqfree(D,m))continue; if(pgcd(N,m,D,m,g)!=0)continue;
   pmul(D,m,D,m,D2);int ks[4],okall=1,sk=0;
   for(int ci=0;ci<4&&okall;ci++){int c=cs[ci];for(int i=0;i<=p;i++)P[i]=xN2[i];for(int i=0;i<=2*m;i++)P[i]=((P[i]-c*D2[i])%Q+Q)%Q;
    int dp=deg(P,p); if(dp!=p){okall=0;break;}
    der(P,p,Pp);int dpp=deg(Pp,p-1);if(dpp<0){okall=0;break;}
    int dg=pgcd(P,p,Pp,dpp,g); if(dg<0)dg=0;
    if(dg>0){ if(!sqfree(g,dg)){okall=0;break;} int ok;pmul(g,dg,g,dg,g2);pdiv(P,p,g2,2*dg,qq,&ok);if(!ok){okall=0;break;} }
    ks[ci]=dg;sk+=dg;}
   if(!okall||sk!=2*m)continue;
   cnt[ks[0]][ks[1]][ks[2]][ks[3]]++;}}
 for(int a=0;a<8;a++)for(int b=0;b<8;b++)for(int c=0;c<8;c++)for(int d=0;d<8;d++)if(cnt[a][b][c][d])printf("(%d,%d,%d,%d) %ld\n",a,b,c,d,cnt[a][b][c][d]);}
