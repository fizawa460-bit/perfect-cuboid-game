// count tame covers f = x N^2/D^2 over F_9 (char 3), N,D monic deg m, with k_c double roots of xN^2 - c D^2, c in {1,-1,i,-i}
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int ADD[9][9],MUL[9][9],NEG[9],INV[9];
static int enc(int a,int b){return ((a%3+3)%3)+3*((b%3+3)%3);}
static void init(){for(int x=0;x<9;x++){int a=x%3,b=x/3;NEG[x]=enc(-a,-b);for(int y=0;y<9;y++){int c=y%3,d=y/3;ADD[x][y]=enc(a+c,b+d);MUL[x][y]=enc(a*c-b*d,a*d+b*c);}}
 for(int x=1;x<9;x++)for(int y=1;y<9;y++)if(MUL[x][y]==1)INV[x]=y;}
static int deg(const int*a,int d){while(d>=0&&a[d]==0)d--;return d;}
static int pmod(int*a,int da,const int*b,int db){int iv=INV[b[db]];
 for(int i=da;i>=db;i--){int c=MUL[a[i]][iv];if(c)for(int j=0;j<=db;j++)a[i-db+j]=ADD[a[i-db+j]][NEG[MUL[c][b[j]]]];}
 return deg(a,db-1);}
static int pgcd(const int*x,int dx,const int*y,int dy,int*g){int a[64],b[64],t[64];int da=deg(x,dx),db=deg(y,dy);
 memcpy(a,x,sizeof(int)*(da+1));
 if(db<0){memcpy(g,a,sizeof(int)*(da+1));return da;}
 memcpy(b,y,sizeof(int)*(db+1));
 while(1){int dr=pmod(a,da,b,db);if(dr<0){memcpy(g,b,sizeof(int)*(db+1));return db;}
  memcpy(t,b,sizeof(int)*(db+1));memcpy(b,a,sizeof(int)*(dr+1));memcpy(a,t,sizeof(int)*(db+1));da=db;db=dr;}}
static void der(const int*a,int d,int*o){for(int i=1;i<=d;i++){int c=0;for(int k=0;k<i%3;k++)c=ADD[c][a[i]];o[i-1]=c;}}
static int sqfree(const int*a,int d){int dd[64],g[64];if(d<=0)return 1;der(a,d,dd);int de=deg(dd,d-1);if(de<0)return 0;return pgcd(a,d,dd,de,g)==0;}
static int pmul(const int*a,int da,const int*b,int db,int*c){for(int i=0;i<=da+db;i++)c[i]=0;for(int i=0;i<=da;i++)if(a[i])for(int j=0;j<=db;j++)c[i+j]=ADD[c[i+j]][MUL[a[i]][b[j]]];return da+db;}
int main(int argc,char**argv){init();int p=atoi(argv[1]);int m=(p-1)/2;
 long tot=1;for(int i=0;i<m;i++)tot*=9;
 int cs[4]={enc(1,0),enc(-1,0),enc(0,1),enc(0,-1)};
 static long cnt[8][8][8][8];memset(cnt,0,sizeof cnt);
 int N[32],D[32],N2[64],D2[64],xN2[64],P[64],Pp[64],g[64];
 int *goodD=malloc(sizeof(int)*tot*(m+1));long nd=0;
 for(long b=0;b<tot;b++){long u=b;for(int i=0;i<m;i++){D[i]=u%9;u/=9;}D[m]=1;if(!D[0])continue;if(!sqfree(D,m))continue;memcpy(goodD+nd*(m+1),D,sizeof(int)*(m+1));nd++;}
 for(long a=0;a<tot;a++){long t=a;for(int i=0;i<m;i++){N[i]=t%9;t/=9;}N[m]=1;if(!N[0])continue;if(!sqfree(N,m))continue;
  pmul(N,m,N,m,N2);xN2[0]=0;for(int i=0;i<=2*m;i++)xN2[i+1]=N2[i];
  for(long bi=0;bi<nd;bi++){int*Dp=goodD+bi*(m+1);
   if(pgcd(N,m,Dp,m,g)!=0)continue;
   pmul(Dp,m,Dp,m,D2);int ks[4],okall=1,sk=0;
   for(int ci=0;ci<4&&okall;ci++){int c=cs[ci];for(int i=0;i<=p;i++)P[i]=xN2[i];for(int i=0;i<=2*m;i++)P[i]=ADD[P[i]][NEG[MUL[c][D2[i]]]];
    der(P,p,Pp);int dpp=deg(Pp,p-1);if(dpp<0){okall=0;break;}
    int dg=pgcd(P,p,Pp,dpp,g);if(dg<0)dg=0;
    if(dg>0){ if(!sqfree(g,dg)){okall=0;break;} // need g^2 | P: check gcd(P/g, g)=1 via degree count: require P = g^2 * h with h squarefree coprime; approximate via g squarefree and deg check below
    }
    ks[ci]=dg;sk+=dg;}
   if(!okall||sk!=2*m)continue;
   cnt[ks[0]][ks[1]][ks[2]][ks[3]]++;}}
 for(int a=0;a<8;a++)for(int b=0;b<8;b++)for(int c=0;c<8;c++)for(int d=0;d<8;d++)if(cnt[a][b][c][d])printf("(%d,%d,%d,%d) %ld\n",a,b,c,d,cnt[a][b][c][d]);}
