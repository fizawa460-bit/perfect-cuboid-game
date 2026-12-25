/* VERIFY-V2: brute-force connected Hurwitz count in S_n (n<=8), fixed branch points.
   usage: hurwitz n "2,2,2,1;2,1,1,1,1,1;..."   prints #tuples (g_1..g_r, product=1, transitive) and /n!  */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 8
#define MAXP 40320
int n, r, np; unsigned char P[MAXP][MAXN]; int typ[MAXP][MAXN+1];
int want[12][MAXN+1]; int *cls[12]; int ncls[12];
static void ctype(const unsigned char *p, int *t){ int seen[MAXN]={0}; int c[MAXN+1]={0};
  for(int i=0;i<n;i++) if(!seen[i]){int l=0,j=i; while(!seen[j]){seen[j]=1;j=p[j];l++;} c[l]++;}
  for(int l=0;l<=n;l++) t[l]=c[l]; }
static int eqt(const int*a,const int*b){for(int l=0;l<=n;l++) if(a[l]!=b[l]) return 0; return 1;}
int idx_of(const unsigned char*p){ /* lehmer code */ int code=0; for(int i=0;i<n;i++){int s=0; for(int j=i+1;j<n;j++) if(p[j]<p[i]) s++; code=code*(n-i)+s;} return code; }
long long total=0; const unsigned char *gs[12];
static int transitive(void){ int seen=1, ch=1; while(ch){ch=0; for(int k=0;k<r;k++) for(int i=0;i<n;i++) if((seen>>i)&1){int y=gs[k][i]; if(!((seen>>y)&1)){seen|=1<<y; ch=1;}}} return seen==(1<<n)-1; }
static void rec(int k, const unsigned char *acc){
  if(k==r-1){ unsigned char inv[MAXN]; for(int i=0;i<n;i++) inv[acc[i]]=i; int t[MAXN+1]; ctype(inv,t);
    if(eqt(t,want[k])){ gs[k]=inv; if(transitive()) total++; } return; }
  for(int a=0;a<ncls[k];a++){ const unsigned char *g=P[cls[k][a]]; unsigned char nx[MAXN];
    for(int i=0;i<n;i++) nx[i]=g[acc[i]]; /* acc then g */ gs[k]=g; rec(k+1,nx); } }
int main(int argc,char**argv){ n=atoi(argv[1]); char *s=strdup(argv[2]); r=0;
  for(char *tok=strtok(s,";"); tok; tok=strtok(NULL,";")){ memset(want[r],0,sizeof(want[r])); for(char*q=tok;*q;){int v=strtol(q,&q,10); want[r][v]++; if(*q==',') q++;} r++; }
  /* enumerate permutations */ unsigned char a[MAXN]; for(int i=0;i<n;i++) a[i]=i; np=0;
  while(1){ memcpy(P[np],a,n); ctype(a,typ[np]); np++; int i=n-2; while(i>=0 && a[i]>a[i+1]) i--; if(i<0) break; int j=n-1; while(a[j]<a[i]) j--; unsigned char t=a[i];a[i]=a[j];a[j]=t; for(int l=i+1,m=n-1;l<m;l++,m--){t=a[l];a[l]=a[m];a[m]=t;} }
  for(int k=0;k<r;k++){ cls[k]=malloc(sizeof(int)*np); ncls[k]=0; for(int p=0;p<np;p++) if(eqt(typ[p],want[k])) cls[k][ncls[k]++]=p; }
  unsigned char id[MAXN]; for(int i=0;i<n;i++) id[i]=i; rec(0,id);
  long long f=1; for(int i=2;i<=n;i++) f*=i;
  printf("tuples %lld  /n! = %lld rem %lld\n", total, total/f, total%f); return 0; }
