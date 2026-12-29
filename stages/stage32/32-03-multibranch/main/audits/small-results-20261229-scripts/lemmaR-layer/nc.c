// random search for tuples (g1,g2,g3,g4) in S_n, g1g2g3g4=1, given cycle types, transitive
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define N 13
static unsigned long long s=88172645463325252ULL;
static unsigned long long rnd(){s^=s<<13;s^=s>>7;s^=s<<17;return s;}
void randperm_type(int*g,int*type,int nt){int a[N];for(int i=0;i<N;i++)a[i]=i;for(int i=N-1;i>0;i--){int j=rnd()%(i+1);int t=a[i];a[i]=a[j];a[j]=t;}
 int pos=0;for(int k=0;k<nt;k++){int L=type[k];for(int m=0;m<L;m++)g[a[pos+m]]=a[pos+(m+1)%L];pos+=L;}}
void ctype(int*g,int*out){int seen[N]={0};int c[N+1]={0};for(int i=0;i<N;i++)if(!seen[i]){int L=0,j=i;while(!seen[j]){seen[j]=1;j=g[j];L++;}c[L]++;}memcpy(out,c,sizeof(int)*(N+1));}
int trans(int*a,int*b,int*c){int seen[N]={0},st[N],sp=0;seen[0]=1;st[sp++]=0;int cnt=1;while(sp){int x=st[--sp];int ys[3]={a[x],b[x],c[x]};for(int k=0;k<3;k++)if(!seen[ys[k]]){seen[ys[k]]=1;cnt++;st[sp++]=ys[k];}}return cnt==N;}
int main(int argc,char**argv){
 // types given as strings
 int T[4][N],nt[4];
 for(int k=0;k<4;k++){nt[k]=0;char*p=argv[1+k];char*tok=strtok(p,",");while(tok){T[k][nt[k]++]=atoi(tok);tok=strtok(NULL,",");}}
 int target[N+1]={0};for(int k=0;k<nt[3];k++)target[T[3][k]]++;
 long trials=atol(argv[5]);long hit=0,hitt=0;int g1[N],g2[N],g3[N],h[N],inv[N],ct[N+1];
 for(long t=0;t<trials;t++){randperm_type(g1,T[0],nt[0]);randperm_type(g2,T[1],nt[1]);randperm_type(g3,T[2],nt[2]);
  for(int i=0;i<N;i++)h[i]=g3[g2[g1[i]]];// apply g1 then g2 then g3
  ctype(h,ct);if(memcmp(ct,target,sizeof(int)*(N+1))==0){hit++;if(trans(g1,g2,g3))hitt++;}}
 printf("trials %ld hits %ld transitive %ld\n",trials,hit,hitt);}
