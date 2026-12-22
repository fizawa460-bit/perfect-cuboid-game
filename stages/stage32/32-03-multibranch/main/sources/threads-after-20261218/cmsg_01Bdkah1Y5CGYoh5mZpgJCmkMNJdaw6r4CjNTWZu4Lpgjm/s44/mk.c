// per target (nu, f1 in cycle i, f2 in cycle j): count 2^t*A, valid(d,S), overlap, invalid, J
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define NM 16
int n,phi,t;unsigned char nu[NM];
typedef struct{unsigned char p[NM];int b;}perm;
perm *AI;long nAI=0,capAI;perm*IV;long nIV=0;unsigned char g[NM];int curb;
void pushAI(){if(nAI==capAI){capAI*=2;AI=realloc(AI,capAI*sizeof(perm));}memcpy(AI[nAI].p,g,NM);AI[nAI].b=curb;nAI++;}
void gen(unsigned mask,int fixed){int i=0;while(i<n&&((mask>>i)&1))i++;if(i==n){if(fixed==phi)pushAI();return;}
 if(fixed<phi){g[i]=i;gen(mask|1u<<i,fixed+1);}
 for(int j=i+1;j<n;j++)if(!((mask>>j)&1)){g[i]=j;g[j]=i;gen(mask|1u<<i|1u<<j,fixed);}
 for(int a=i+1;a<n;a++)if(!((mask>>a)&1))for(int b=i+1;b<n;b++)if(b!=a&&!((mask>>b)&1))for(int c=i+1;c<n;c++)if(c!=a&&c!=b&&!((mask>>c)&1)){
   g[i]=a;g[a]=b;g[b]=c;g[c]=i;curb++;gen(mask|1u<<i|1u<<a|1u<<b|1u<<c,fixed);curb--;}}
int ctype(const unsigned char*p,int*f,int*c4){*f=0;*c4=0;char s[NM]={0};for(int i=0;i<n;i++)if(!s[i]){int l=0,j=i;while(!s[j]){s[j]=1;j=p[j];l++;}if(l==1)(*f)++;else if(l==4)(*c4)++;else if(l!=2)return 0;}return 1;}
int trans3(const unsigned char*a,const unsigned char*b,const unsigned char*c){unsigned seen=1;int st[NM],sp=0;st[sp++]=0;
 while(sp){int x=st[--sp];int nb[3]={a[x],b[x],c?c[x]:a[x]};for(int k=0;k<3;k++)if(!((seen>>nb[k])&1)){seen|=1u<<nb[k];st[sp++]=nb[k];}}return seen==(1u<<n)-1;}
void comp(unsigned char*r,const unsigned char*p,const unsigned char*q){for(int i=0;i<n;i++)r[i]=p[q[i]];} // r = p o q (q first)
int clen(const unsigned char*p,int x){int l=1,j=p[x];while(j!=x){j=p[j];l++;}return l;}
int parts[NM],np,cyc[NM];
// stats indexed by (cycle of f1, cycle of f2); we use first-cycle representatives only: f1 fixed point point index, f2 index
long long AK[3][3][NM][NM],DK[3][3][NM][NM],Ai[NM][NM],Aii[NM][NM],Di[NM][NM],Dii[NM][NM],Ass[NM][NM],Dss[NM][NM],As1[NM][NM],Ds1[NM][NM],S2A[NM][NM],VAL[NM][NM],VALA[NM][NM],OVL[NM][NM],INV[NM][NM],JJ[NM][NM],Dc[NM][NM],Ac[NM][NM];
void doclass(){int k=0;for(int i=0;i<np;i++){int L=parts[i];for(int j=0;j<L;j++){nu[k+j]=k+(j+1)%L;cyc[k+j]=i;}k+=L;}
 int f=np;t=f-2+phi;if(t<0||2*t>n)return;
 memset(S2A,0,sizeof S2A);memset(AK,0,sizeof AK);memset(DK,0,sizeof DK);memset(Ass,0,sizeof Ass);memset(Ai,0,sizeof Ai);memset(Aii,0,sizeof Aii);memset(Di,0,sizeof Di);memset(Dii,0,sizeof Dii);memset(Dss,0,sizeof Dss);memset(As1,0,sizeof As1);memset(Ds1,0,sizeof Ds1);memset(VAL,0,sizeof VAL);memset(VALA,0,sizeof VALA);memset(OVL,0,sizeof OVL);memset(INV,0,sizeof INV);memset(JJ,0,sizeof JJ);memset(Dc,0,sizeof Dc);memset(Ac,0,sizeof Ac);
 // A side: X1 then X2 = X1^{-1} nu ; product convention X1 o X2 = nu  (X2 applied first)
 for(long a=0;a<nAI;a++){if(AI[a].b>t)continue;const unsigned char*X1=AI[a].p;unsigned char iX1[NM],X2[NM];for(int i=0;i<n;i++)iX1[X1[i]]=i;
   comp(X2,iX1,nu);int ff,c4;if(!ctype(X2,&ff,&c4)||ff!=phi||c4!=t-AI[a].b)continue;if(!trans3(X1,X2,0))continue;
   int fa=-1,fb=-1;for(int i=0;i<n;i++){if(X1[i]==i)fa=i;if(X2[i]==i)fb=i;}int ci=cyc[fa],cj=cyc[fb];
   Ac[ci][cj]++; S2A[ci][cj]+=1LL<<t;
   {int s1,s2; int g=X2[fa]; s1=(clen(X2,fa)==4)||(clen(X1,g)==4); int h=X1[fb]; s2=(clen(X1,fb)==4)||(clen(X2,h)==4);
    if(clen(X2,fa)==4)Ai[ci][cj]++;else if(clen(X1,g)==4)Aii[ci][cj]++; if(s1)As1[ci][cj]++; if(s1&&s2)Ass[ci][cj]++; {int k1=clen(X2,fa)==4?1:(clen(X1,g)==4?2:0);int k2=clen(X1,fb)==4?1:(clen(X2,h)==4?2:0);AK[k1][k2][ci][cj]++;}}
   continue;
   // diagonals: list 4-cycles of X1 and X2
   int d1[NM][2][2],m1=0,d2[NM][2][2],m2=0;char s[NM];
   memset(s,0,NM);for(int i=0;i<n;i++)if(!s[i]){int c[8],l=0,j=i;while(!s[j]){s[j]=1;c[l++]=j;j=X1[j];}if(l==4){d1[m1][0][0]=c[0];d1[m1][0][1]=c[2];d1[m1][1][0]=c[1];d1[m1][1][1]=c[3];m1++;}}
   memset(s,0,NM);for(int i=0;i<n;i++)if(!s[i]){int c[8],l=0,j=i;while(!s[j]){s[j]=1;c[l++]=j;j=X2[j];}if(l==4){d2[m2][0][0]=c[0];d2[m2][0][1]=c[2];d2[m2][1][0]=c[1];d2[m2][1][1]=c[3];m2++;}}
   for(int ch=0;ch<(1<<t);ch++){int used[NM]={0},ok=1;
     for(int q=0;q<m1&&ok;q++){int w=(ch>>q)&1;int u=d1[q][w][0],v=d1[q][w][1];if(used[u]||used[v])ok=0;used[u]=used[v]=1;}
     for(int q=0;q<m2&&ok;q++){int w=(ch>>(m1+q))&1;int u=d2[q][w][0],v=d2[q][w][1];if(used[u]||used[v])ok=0;used[u]=used[v]=1;}
     if(ok)VALA[ci][cj]++;else OVL[ci][cj]++;}
 }
 // D side: x1 o y o x2 = nu
 for(long a=0;a<nIV;a++){const unsigned char*x1=IV[a].p;
   for(long b=0;b<nIV;b++){const unsigned char*x2=IV[b].p;unsigned char y[NM],tmp[NM],ix2[NM];
     // y = x1^{-1} nu x2^{-1} = x1 nu x2
     for(int i=0;i<n;i++)ix2[x2[i]]=i; comp(tmp,nu,ix2); comp(y,x1,tmp);
     int ok=1,cnt=0;for(int i=0;i<n;i++){if(y[y[i]]!=i){ok=0;break;}if(y[i]!=i)cnt++;}
     if(!ok||cnt!=2*t)continue; if(!trans3(x1,y,x2))continue;
     int c=-1,d=-1;for(int i=0;i<n;i++){if(x1[i]==i)c=i;if(x2[i]==i)d=i;}int ci=cyc[c],cj=cyc[d];Dc[ci][cj]++;
     {int s1=(y[c]!=c)||(y[x2[c]]!=x2[c]); int s2=(y[d]!=d)||(y[x1[d]]!=x1[d]); if(y[c]!=c)Di[ci][cj]++;else if(y[x2[c]]!=x2[c])Dii[ci][cj]++; if(s1)Ds1[ci][cj]++; if(s1&&s2)Dss[ci][cj]++; {int m1=y[c]!=c?1:(y[x2[c]]!=x2[c]?2:0);int m2=y[d]!=d?1:(y[x1[d]]!=x1[d]?2:0);DK[m1][m2][ci][cj]++;}}
     continue;
     int tr[NM][2],m=0;for(int i=0;i<n;i++)if(y[i]>i){tr[m][0]=i;tr[m][1]=y[i];m++;}
     for(int S=0;S<(1<<t);S++){unsigned char yS[NM],yT[NM],X1[NM],X2[NM];for(int i=0;i<n;i++){yS[i]=i;yT[i]=i;}
       int jflag=0;
       for(int q=0;q<m;q++){int u=tr[q][0],v=tr[q][1];if((S>>q)&1){yS[u]=v;yS[v]=u;if(u==c||v==c)jflag=1;}else{yT[u]=v;yT[v]=u;if(u==d||v==d)jflag=1;}}
       comp(X1,x1,yS);comp(X2,yT,x2);int f1,a1,f2,a2;int v=ctype(X1,&f1,&a1)&&ctype(X2,&f2,&a2)&&f1==phi&&f2==phi&&a1==__builtin_popcount(S)&&a2==t-__builtin_popcount(S);
       if(v)VAL[ci][cj]++;else{INV[ci][cj]++;if(jflag)JJ[ci][cj]++;}}
   }}
 for(int i=0;i<np;i++)for(int j=0;j<np;j++)if(i!=j){
   printf("P");for(int q=0;q<np;q++)if(q!=i&&q!=j)printf(" %d",parts[q]);
   printf(" | %d %d",parts[i],parts[j]);long long q=parts[i]*parts[j];
   for(int a=1;a<3;a++)for(int b=1;b<3;b++)printf(" A%d%d %lld",a,b,AK[a][b][i][j]/q);
   for(int a=1;a<3;a++)for(int b=1;b<3;b++)printf(" D%d%d %lld",a,b,DK[a][b][i][j]/q);
   printf(" A %lld D %lld\n",Ac[i][j]/q,Dc[i][j]/q);}
}
void partsgen(int rem,int maxp){if(rem==0){doclass();return;}for(int p=(rem<maxp?rem:maxp);p>=1;p--){parts[np++]=p;partsgen(rem-p,p);np--;}}
int main(int argc,char**argv){n=atoi(argv[1]);phi=n%2;capAI=1024;AI=malloc(capAI*sizeof(perm));gen(0,0);
 IV=malloc(sizeof(perm)*(nAI+1));for(long a=0;a<nAI;a++)if(AI[a].b==0)IV[nIV++]=AI[a];
 partsgen(n,n);}
