#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define N 13
static unsigned long long s=1234567ULL;
static unsigned long long rnd(){s^=s<<13;s^=s>>7;s^=s<<17;return s;}
void rp(int*g,int*type,int nt){int a[N];for(int i=0;i<N;i++)a[i]=i;for(int i=N-1;i>0;i--){int j=rnd()%(i+1);int t=a[i];a[i]=a[j];a[j]=t;}int pos=0;for(int k=0;k<nt;k++){int L=type[k];for(int m=0;m<L;m++)g[a[pos+m]]=a[pos+(m+1)%L];pos+=L;}}
void ct(int*g,int*c){int seen[N]={0};memset(c,0,sizeof(int)*(N+1));for(int i=0;i<N;i++)if(!seen[i]){int L=0,j=i;while(!seen[j]){seen[j]=1;j=g[j];L++;}c[L]++;}}
int tr(int*a,int*b){int seen[N]={0},st[N],sp=0;seen[0]=1;st[sp++]=0;int cnt=1;while(sp){int x=st[--sp];int ys[2]={a[x],b[x]};for(int k=0;k<2;k++)if(!seen[ys[k]]){seen[ys[k]]=1;cnt++;st[sp++]=ys[k];}}return cnt==N;}
int main(int argc,char**argv){int T[3][N],nt[3];for(int k=0;k<3;k++){nt[k]=0;char*tok=strtok(argv[1+k],",");while(tok){T[k][nt[k]++]=atoi(tok);tok=strtok(NULL,",");}}
 int tg[N+1]={0};for(int k=0;k<nt[2];k++)tg[T[2][k]]++;long trials=atol(argv[4]),h=0,ht=0;int g1[N],g2[N],hh[N],c[N+1];
 for(long t=0;t<trials;t++){rp(g1,T[0],nt[0]);rp(g2,T[1],nt[1]);for(int i=0;i<N;i++)hh[i]=g2[g1[i]];ct(hh,c);if(!memcmp(c,tg,sizeof(int)*(N+1))){h++;if(tr(g1,g2))ht++;}}
 printf("trials %ld hits %ld transitive %ld\n",trials,h,ht);}
