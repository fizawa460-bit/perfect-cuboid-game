// twisted Frobenius count: covers f=x N^2/D^2 over F_{l^2}=F_l[i] (l=3 mod 4) with f^sigma = M f, M:y->1/y renormalized.
// also untwisted count over F_l for l=1 mod 4 is NOT done here.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int L,Q; static int *ADD,*MUL,*NEG,*INV,*FR;
#define A(x,y) ADD[(x)*Q+(y)]
#define M(x,y) MUL[(x)*Q+(y)]
static int enc(long a,long b){a%=L;if(a<0)a+=L;b%=L;if(b<0)b+=L;return a+L*b;}
static void init(){Q=L*L;ADD=malloc(sizeof(int)*Q*Q);MUL=malloc(sizeof(int)*Q*Q);NEG=malloc(sizeof(int)*Q);INV=malloc(sizeof(int)*Q);FR=malloc(sizeof(int)*Q);
 for(int x=0;x<Q;x++){int a=x%L,b=x/L;NEG[x]=enc(-a,-b);FR[x]=enc(a,-b);for(int y=0;y<Q;y++){int c=y%L,d=y/L;ADD[x*Q+y]=enc(a+c,b+d);MUL[x*Q+y]=enc((long)a*c-(long)b*d,(long)a*d+(long)b*c);}}
 for(int x=1;x<Q;x++)for(int y=1;y<Q;y++)if(M(x,y)==1){INV[x]=y;break;}}
static int pw(int x,long e){int r=1;while(e){if(e&1)r=M(r,x);x=M(x,x);e>>=1;}return r;}
static int deg(const int*a,int d){while(d>=0&&a[d]==0)d--;return d;}
static int pmod(int*a,int da,const int*b,int db){int iv=INV[b[db]];
 for(int i=da;i>=db;i--){int c=M(a[i],iv);if(c)for(int j=0;j<=db;j++)a[i-db+j]=A(a[i-db+j],NEG[M(c,b[j])]);}
 return deg(a,db-1);}
static int pgcd(const int*x,int dx,const int*y,int dy,int*g){int a[64],b[64],t[64];int da=deg(x,dx),db=deg(y,dy);
 memcpy(a,x,sizeof(int)*(da+1));
 if(db<0){memcpy(g,a,sizeof(int)*(da+1));return da;}
 memcpy(b,y,sizeof(int)*(db+1));
 while(1){int dr=pmod(a,da,b,db);if(dr<0){memcpy(g,b,sizeof(int)*(db+1));return db;}
  memcpy(t,b,sizeof(int)*(db+1));memcpy(b,a,sizeof(int)*(dr+1));memcpy(a,t,sizeof(int)*(db+1));da=db;db=dr;}}
static void der(const int*a,int d,int*o){for(int i=1;i<=d;i++)o[i-1]=M(a[i],enc(i,0));}
static int sqfree(const int*a,int d){int dd[64],g[64];if(d<=0)return 1;der(a,d,dd);int de=deg(dd,d-1);if(de<0)return 0;return pgcd(a,d,dd,de,g)==0;}
static int pmul(const int*a,int da,const int*b,int db,int*c){for(int i=0;i<=da+db;i++)c[i]=0;for(int i=0;i<=da;i++)if(a[i])for(int j=0;j<=db;j++)c[i+j]=A(c[i+j],M(a[i],b[j]));return da+db;}
// monic reversal: x^m P(lam/x)/P(0)
static void rev(const int*P,int m,int lam,int*R){int lp=1;int iv=INV[P[0]];for(int k=0;k<=m;k++){R[m-k]=M(M(P[k],lp),iv);lp=M(lp,lam);}}
int main(int argc,char**argv){int p=atoi(argv[1]);L=atoi(argv[2]);init();int m=(p-1)/2;
 long tot=1;for(int i=0;i<m;i++)tot*=Q;
 long e=2L*m*L-1;
 // lam lists by value
 int *cntv=calloc(Q,sizeof(int)); int **lv=malloc(sizeof(int*)*Q);
 for(int v=0;v<Q;v++)lv[v]=malloc(sizeof(int)*Q);
 for(int la=1;la<Q;la++){int v=pw(la,e);lv[v][cntv[v]++]=la;}
 int cs[4]={enc(1,0),enc(-1,0),enc(0,1),enc(0,-1)};
 static long cnt[8][8][8][8];memset(cnt,0,sizeof cnt);
 int N[32],D[32],Nt[32],Dt[32],N2[64],D2[64],P[64],Pp[64],g[64];
 for(long a=0;a<tot;a++){long t=a;for(int i=0;i<m;i++){N[i]=t%Q;t/=Q;}N[m]=1;if(!N[0])continue;
  int v=pw(N[0],2L*L+2);if(!cntv[v])continue;
  if(!sqfree(N,m))continue;
  for(int li=0;li<cntv[v];li++){int lam=lv[v][li];
   rev(N,m,lam,Nt);for(int i=0;i<=m;i++)D[i]=FR[Nt[i]];
   if(!D[0])continue;
   int r=M(D[0],INV[N[0]]);if(M(r,r)!=lam)continue;
   rev(D,m,lam,Dt);int ok=1;for(int i=0;i<=m;i++)if(Dt[i]!=FR[N[i]]){ok=0;break;}if(!ok)continue;
   if(!sqfree(D,m))continue;if(pgcd(N,m,D,m,g)!=0)continue;
   pmul(N,m,N,m,N2);pmul(D,m,D,m,D2);int ks[4],okall=1,sk=0;
   for(int ci=0;ci<4&&okall;ci++){int c=cs[ci];P[0]=0;for(int i=0;i<=2*m;i++)P[i+1]=N2[i];for(int i=0;i<=2*m;i++)P[i]=A(P[i],NEG[M(c,D2[i])]);
    der(P,p,Pp);int dpp=deg(Pp,p-1);if(dpp<0){okall=0;break;}
    int dg=pgcd(P,p,Pp,dpp,g);if(dg<0)dg=0;if(dg>0&&!sqfree(g,dg)){okall=0;break;}
    ks[ci]=dg;sk+=dg;}
   if(!okall||sk!=2*m)continue;
   cnt[ks[0]][ks[1]][ks[2]][ks[3]]++;}}
 printf("p=%d l=%d twisted counts (k1,k-1,ki,k-i):\n",p,L);
 for(int a=0;a<8;a++)for(int b=0;b<8;b++)for(int c=0;c<8;c++)for(int d=0;d<8;d++)if(cnt[a][b][c][d])printf("(%d,%d,%d,%d) %ld\n",a,b,c,d,cnt[a][b][c][d]);}
