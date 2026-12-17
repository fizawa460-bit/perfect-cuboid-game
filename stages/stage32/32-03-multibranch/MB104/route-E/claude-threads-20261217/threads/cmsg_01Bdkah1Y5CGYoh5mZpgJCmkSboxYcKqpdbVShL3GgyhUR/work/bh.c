// brute force Hurwitz count, degree n<=11: fix g0 in class T0, loop g1 in T1, g2 in T2, g3=(g0g1g2)^-1 in T3, transitive.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned char u8;
int n;
static void typ(const u8*s,int*t){int seen[16]={0};memset(t,0,sizeof(int)*17);for(int i=0;i<n;i++)if(!seen[i]){int l=0,j=i;while(!seen[j]){seen[j]=1;j=s[j];l++;}t[l]++;}}
static int eqt(int*a,int*b){for(int i=1;i<=n;i++)if(a[i]!=b[i])return 0;return 1;}
static void parse(char*s,int*t){memset(t,0,sizeof(int)*17);int tot=0;char*p=strtok(s,",");while(p){int k=atoi(p);t[k]++;tot+=k;p=strtok(NULL,",");}t[1]+=n-tot;}
u8 *L1,*L2;long N1=0,N2=0;int T0[17],T1[17],T2[17],T3[17];u8 g0[16];int have0=0;
static void gen(u8*a,int k){ if(k==n){int t[17];typ(a,t);
   if(!have0&&eqt(t,T0)){memcpy(g0,a,n);have0=1;}
   if(eqt(t,T1)){memcpy(L1+N1*n,a,n);N1++;}
   if(eqt(t,T2)){memcpy(L2+N2*n,a,n);N2++;} return;}
 for(int i=k;i<n;i++){u8 x=a[k];a[k]=a[i];a[i]=x;gen(a,k+1);x=a[k];a[k]=a[i];a[i]=x;}}
int main(int ac,char**av){n=atoi(av[1]);parse(av[2],T0);parse(av[3],T1);parse(av[4],T2);parse(av[5],T3);
 L1=malloc(5000000L*n);L2=malloc(5000000L*n);u8 a[16];for(int i=0;i<n;i++)a[i]=i;gen(a,0);
 long cnt=0;
 for(long i=0;i<N1;i++){u8*g1=L1+i*n;u8 g01[16];for(int x=0;x<n;x++)g01[x]=g0[g1[x]];
  for(long j=0;j<N2;j++){u8*g2=L2+j*n;u8 h[16],g3[16];for(int x=0;x<n;x++)h[x]=g01[g2[x]];for(int x=0;x<n;x++)g3[h[x]]=x;
   int t[17];typ(g3,t);if(!eqt(t,T3))continue;
   int seen=1,st[16],sp=0;st[sp++]=0;int mask=1;
   while(sp){int x=st[--sp];int ys[3]={g0[x],g1[x],g2[x]};for(int q=0;q<3;q++){int y=ys[q];if(!(mask>>y&1)){mask|=1<<y;st[sp++]=y;seen++;}}}
   if(seen==n)cnt++;}}
 // size of class T0
 double c0=1;for(int i=1;i<=n;i++)c0*=i;for(int k=1;k<=n;k++)for(int j=1;j<=T0[k];j++)c0/=(k*j);
 printf("N1=%ld N2=%ld cnt=%ld  h=%.4f\n",N1,N2,cnt,cnt*c0/ (double)({double f=1;for(int i=1;i<=n;i++)f*=i;f;}));return 0;}
