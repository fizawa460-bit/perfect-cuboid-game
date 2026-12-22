// odd n: break down D by chord status of fixed points c (of x1), d (of x2); compare with A.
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
int isAIp(const unsigned char*p,int want4){int f=0,c4=0;char s[NM]={0};for(int i=0;i<n;i++)if(!s[i]){int l=0,j=i;while(!s[j]){s[j]=1;j=p[j];l++;}if(l==1)f++;else if(l==4)c4++;else if(l!=2)return 0;}return f==phi&&c4==want4;}
int trans3(const unsigned char*a,const unsigned char*b,const unsigned char*c){unsigned seen=1;int st[NM],sp=0;st[sp++]=0;
 while(sp){int x=st[--sp];int nb[3]={a[x],b[x],c?c[x]:a[x]};for(int k=0;k<3;k++)if(!((seen>>nb[k])&1)){seen|=1u<<nb[k];st[sp++]=nb[k];}}return seen==(1u<<n)-1;}
int parts[NM],np;
void doclass(){int k=0;for(int i=0;i<np;i++){int L=parts[i];for(int j=0;j<L;j++)nu[k+j]=k+(j+1)%L;k+=L;}
 int f=np;t=f-2+phi;if(t<0)return;
 long long A=0,D=0,Dcat[2][2][2]={{{0}}};long long Asame=0,Dsame=0;static long long PA[NM][NM],PD[NM][NM],PC[NM][NM][4];memset(PA,0,sizeof PA);memset(PD,0,sizeof PD);memset(PC,0,sizeof PC);int cyc[NM];{int k2=0;for(int i=0;i<np;i++){for(int j=0;j<parts[i];j++)cyc[k2+j]=i;k2+=parts[i];}}
 for(long a=0;a<nAI;a++){if(AI[a].b>t)continue;const unsigned char*X1=AI[a].p;unsigned char iX1[NM],X2[NM];for(int i=0;i<n;i++)iX1[X1[i]]=i;
   for(int j=0;j<n;j++)X2[j]=nu[iX1[j]];
   if(isAIp(X2,t-AI[a].b)&&trans3(X1,X2,0)){A++;int fa=-1,fb=-1;for(int i=0;i<n;i++){if(X1[i]==i)fa=i;if(X2[i]==i)fb=i;}if(cyc[fa]==cyc[fb])Asame++;PA[cyc[fa]][cyc[fb]]++;}}
 for(long a=0;a<nIV;a++){const unsigned char*x1=IV[a].p;unsigned char nx[NM];for(int i=0;i<n;i++)nx[i]=nu[x1[i]];
   for(long b=0;b<nIV;b++){const unsigned char*x2=IV[b].p;unsigned char y[NM];int ok=1,cnt=0;
     for(int i=0;i<n;i++)y[i]=x2[nx[i]];
     for(int i=0;i<n;i++){if(y[y[i]]!=i){ok=0;break;}if(y[i]!=i)cnt++;}
     if(!ok||cnt!=2*t)continue; if(!trans3(x1,y,x2))continue;
     D++;int c=-1,d=-1;for(int i=0;i<n;i++){if(x1[i]==i)c=i;if(x2[i]==i)d=i;}if(cyc[c]==cyc[d])Dsame++;PD[cyc[c]][cyc[d]]++;PC[cyc[c]][cyc[d]][(y[c]!=c)*2+(y[d]!=d)]++;
     Dcat[c==d][y[c]!=c][y[d]!=d]++;}}
 if(A||D){printf("nu=(");for(int i=0;i<np;i++)printf("%d%s",parts[i],i<np-1?",":"");
   for(int i=0;i<np;i++)for(int j=0;j<np;j++)if(PA[i][j]||PD[i][j])if(i!=j)printf(" [%d,%d]A%lld/D%lld(%lld,%lld,%lld,%lld)",parts[i],parts[j],PA[i][j],PD[i][j],PC[i][j][0],PC[i][j][1],PC[i][j][2],PC[i][j][3]);printf(") t=%d A=%lld (same:%lld) D=%lld (same:%lld) | c!=d: none %lld cOnly %lld dOnly %lld both %lld | c=d: none %lld chord %lld\n",t,A,Asame,D,Dsame,Dcat[0][0][0],Dcat[0][1][0],Dcat[0][0][1],Dcat[0][1][1],Dcat[1][0][0],Dcat[1][1][1]);}}
void partsgen(int rem,int maxp){if(rem==0){doclass();return;}for(int p=(rem<maxp?rem:maxp);p>=1;p--){parts[np++]=p;partsgen(rem-p,p);np--;}}
int main(int argc,char**argv){n=atoi(argv[1]);phi=n%2;capAI=1024;AI=malloc(capAI*sizeof(perm));gen(0,0);
 IV=malloc(sizeof(perm)*(nAI+1));for(long a=0;a<nAI;a++)if(AI[a].b==0)IV[nIV++]=AI[a];
 partsgen(n,n);}
