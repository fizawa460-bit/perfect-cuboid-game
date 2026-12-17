// F_l-rational legs f=xN^2/D^2 (deg p, N,D monic deg m) with full fiber (2^m,1) over c=1,
// via odd lift: yN(y^2)-D(y^2)=(y-s)A(y)^2. Enumerate s, A (a_{m-1} forced). Output counts by type.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int Q; static int inv[200]; static unsigned char MT[64][64], SB[64][64];
static int deg(const int*a,int d){while(d>=0&&a[d]==0)d--;return d;}
static int pmod(int*a,int da,const int*b,int db){int iv=inv[b[db]];
 for(int i=da;i>=db;i--){int c=MT[a[i]][iv];if(c){const unsigned char*mc=MT[c];for(int j=0;j<=db;j++)a[i-db+j]=SB[a[i-db+j]][mc[b[j]]];}}
 return deg(a,db-1);}
static int pgcd(const int*x,int dx,const int*y,int dy,int*g){int a[64],b[64],t[64];int da=deg(x,dx),db=deg(y,dy);
 memcpy(a,x,sizeof(int)*(da+1));
 if(db<0){memcpy(g,a,sizeof(int)*(da+1));return da;}
 memcpy(b,y,sizeof(int)*(db+1));
 while(1){int dr=pmod(a,da,b,db);if(dr<0){memcpy(g,b,sizeof(int)*(db+1));return db;}
  memcpy(t,b,sizeof(int)*(db+1));memcpy(b,a,sizeof(int)*(dr+1));memcpy(a,t,sizeof(int)*(db+1));da=db;db=dr;}}
static void der(const int*a,int d,int*o){for(int i=1;i<=d;i++)o[i-1]=MT[a[i]][i%Q];}
static int sqfree(const int*a,int d){int dd[64],g[64];if(d<=0)return 1;der(a,d,dd);int de=deg(dd,d-1);if(de<0)return 0;return pgcd(a,d,dd,de,g)==0;}
static int pmul(const int*a,int da,const int*b,int db,int*c){for(int i=0;i<=da+db;i++)c[i]=0;for(int i=0;i<=da;i++)if(a[i])for(int j=0;j<=db;j++)c[i+j]+=a[i]*b[j];for(int i=0;i<=da+db;i++)c[i]%=Q;return da+db;}
static int pdivok(const int*a,int da,const int*b,int db){int r[64];memcpy(r,a,sizeof(int)*(da+1));int iv=inv[b[db]];
 for(int i=da;i>=db;i--){int c=r[i]*iv%Q;if(c)for(int j=0;j<=db;j++)r[i-db+j]=((r[i-db+j]-c*b[j])%Q+Q)%Q;}
 return deg(r,db-1)<0;}
int main(int argc,char**argv){int p=atoi(argv[1]);Q=atoi(argv[2]);int m=(p-1)/2;int K=atoi(argv[3]);int d=p-2*K;
 for(int a=1;a<Q;a++)for(int b=1;b<Q;b++)if(a*b%Q==1)inv[a]=b;
 for(int a=0;a<Q;a++)for(int b=0;b<Q;b++){MT[a][b]=a*b%Q;SB[a][b]=(a-b+Q)%Q;}
 int I=-1;for(int x=2;x<Q;x++)if(x*x%Q==Q-1){I=x;break;} if(I<0){printf("no i\n");return 0;}
 int cs[4]={1,Q-1,I,Q-I}; int inv2=inv[2];
 static long cnt[16][16][16];memset(cnt,0,sizeof cnt);
 long tot=1;for(int i=0;i<d+K-1;i++)tot*=Q;
 int A[32],Am[32],A2[64],Am2[64],Y1[64],Y2[64],N[32],D[32],N2[64],D2[64],xN2[64],P[64],Pp[64],g[64],g2[64];
 int H[32],Hm[32];
 int st=argc>4?atoi(argv[4]):0,sp=argc>5?atoi(argv[5]):1;
 for(long t=st;t<tot;t+=sp){long u=t;for(int i=0;i<d;i++){H[i]=u%Q;u/=Q;}H[d]=1;for(int i=0;i<K-1;i++){A[i]=u%Q;u/=Q;}
   A[K-1]=(Q-(1+H[d-1])%Q)%Q*inv2%Q;A[K]=1;
   for(int i=0;i<=d;i++)Hm[i]=((d-i)%2==0)?H[i]:(Q-H[i])%Q; // -H(-y), monic (d odd)
   for(int i=0;i<=K;i++)Am[i]=((K-i)%2==0)?A[i]:(Q-A[i])%Q; // +-A(-y) monic
   pmul(A,K,A,K,A2);pmul(Am,K,Am,K,Am2);
   pmul(Am2,2*K,Hm,d,Y1);pmul(A2,2*K,H,d,Y2);
   for(int j=0;j<=m;j++){N[j]=(Y1[2*j+1]+Y2[2*j+1])%Q*inv2%Q; D[j]=(Y1[2*j]-Y2[2*j]+Q)%Q*inv2%Q;}
   if(N[m]!=1||D[m]!=1){fprintf(stderr,"norm err\n");return 1;}
   if(!N[0]||!D[0])continue; if(!sqfree(N,m)||!sqfree(D,m))continue; if(pgcd(N,m,D,m,g)!=0)continue;
   pmul(N,m,N,m,N2);xN2[0]=0;for(int i=0;i<=2*m;i++)xN2[i+1]=N2[i];pmul(D,m,D,m,D2);
   int ks[4],okall=1,sk=0;
   for(int ci=0;ci<4&&okall;ci++){int c=cs[ci];for(int i=0;i<=p;i++)P[i]=xN2[i];for(int i=0;i<=2*m;i++)P[i]=((P[i]-c*D2[i])%Q+Q)%Q;
    der(P,p,Pp);int dpp=deg(Pp,p-1);if(dpp<0){okall=0;break;}
    int dg=pgcd(P,p,Pp,dpp,g); if(dg<0)dg=0;
    if(dg>0){ if(!sqfree(g,dg)){okall=0;break;} pmul(g,dg,g,dg,g2);if(!pdivok(P,p,g2,2*dg)){okall=0;break;} }
    ks[ci]=dg;sk+=dg;}
   if(!okall||sk!=2*m||ks[0]!=K)continue;
   cnt[ks[1]][ks[2]][ks[3]]++;}
 for(int a=0;a<16;a++)for(int b=0;b<16;b++)for(int c=0;c<16;c++)if(cnt[a][b][c])printf("%d%d%d%d %ld\n",K,a,b,c,cnt[a][b][c]);}
