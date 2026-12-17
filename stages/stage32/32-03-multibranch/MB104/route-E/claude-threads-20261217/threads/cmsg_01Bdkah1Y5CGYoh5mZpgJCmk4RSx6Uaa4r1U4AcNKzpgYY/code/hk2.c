// independent hook sums over partitions with prescribed 4-core, built from 4-quotients on an abacus
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64; typedef __uint128_t u128;
#define NP 3
static const u64 PR[NP]={2305843009213693951ULL,1000000007ULL,998244353ULL};
static u64 mulm(u64 a,u64 b,u64 p){return (u64)((u128)a*b%p);}
static u64 powm(u64 a,u64 e,u64 p){u64 r=1;a%=p;while(e){if(e&1)r=mulm(r,a,p);a=mulm(a,a,p);e>>=1;}return r;}
// partitions storage
#define MAXJ 26
int npart[MAXJ+1]; int *plist[MAXJ+1]; // each partition stored as MAXJ ints (padded 0)
void genp(int n,int mx,int *cur,int len,int tot){
  if(n==0){int *d=plist[tot]+npart[tot]*MAXJ; memset(d,0,sizeof(int)*MAXJ); for(int i=0;i<len;i++)d[i]=cur[i]; npart[tot]++; return;}
  for(int k=(n<mx?n:mx);k>=1;k--){cur[len]=k;genp(n-k,k,cur,len+1,tot);}
}
long long cntp(int n,int mx){ if(n==0)return 1; long long s=0; for(int k=(n<mx?n:mx);k>=1;k--) s+=cntp(n-k,k); return s;}
int L; int core[8]; int corelen; int nr[4];
u64 acc[NP]; long long count;
int withc;
void evalbeta(char *isb,int maxpos){
  // lambda from beta
  int lam[400]; int nl=0;
  for(int x=maxpos;x>=0;x--) if(isb[x]){ lam[nl]=x-(L-1-nl); nl++; }
  // 2-quotient sizes
  long long nus[2]={0,0}; long long nn[2]={0,0};
  for(int x=0;x<=maxpos;x++) if(isb[x]){ int r=x&1; nus[r]+=x/2 - nn[r]; nn[r]++; }
  long long LL=nus[0]-nus[1];
  // content sum
  long long c=0; for(int i=0;i<nl;i++){ long long li=lam[i]; c+= li*(li+1)/2 - (long long)(i+1)*li; }
  // hooks
  int gaps[400]; int ng=0; u64 ho[NP],h4[NP]; for(int k=0;k<NP;k++){ho[k]=1;h4[k]=1;}
  int tot=0;
  for(int x=0;x<=maxpos;x++){
    if(!isb[x]){gaps[ng++]=x;continue;}
    for(int g=0;g<ng;g++){ int h=x-gaps[g]; tot++;
      if(h&1){for(int k=0;k<NP;k++)ho[k]=mulm(ho[k],h,PR[k]);}
      else if(h%4==0){for(int k=0;k<NP;k++)h4[k]=mulm(h4[k],h,PR[k]);}
    }
  }
  // sgn2: slide beads down by 2
  char b[600]; memcpy(b,isb,maxpos+1); int sg=1; int moved=1;
  while(moved){moved=0; for(int x=2;x<=maxpos;x++) if(b[x]&&!b[x-2]){ if(b[x-1]) sg=-sg; b[x]=0;b[x-2]=1; moved=1; } }
  for(int k=0;k<NP;k++){
    u64 p=PR[k]; u64 v=mulm(ho[k], powm(mulm(h4[k],h4[k],p),p-2,p),p);
    if(withc){ long long cl=c; if(withc==2) cl=c*(long long)LL; long long cc=cl%(long long)p; if(cc<0)cc+=p; v=mulm(v,(u64)cc,p);} 
    if(sg<0) v=(p-v)%p;
    acc[k]=(acc[k]+v)%p;
  }
  count++;
}
int main(int argc,char**argv){
  int j=atoi(argv[1]); // quotient total size
  corelen=argc-3; withc=atoi(argv[2]);
  for(int i=0;i<corelen;i++)core[i]=atoi(argv[3+i]);
  for(int n=0;n<=j;n++){ plist[n]=malloc(sizeof(int)*MAXJ*cntp(n,n)); npart[n]=0; int cur[MAXJ]; genp(n,n,cur,0,n);} 
  L=4*(j+4);
  // core beta set
  char cb[600]; memset(cb,0,sizeof cb);
  for(int i=0;i<L;i++){ int li=i<corelen?core[i]:0; cb[li+L-1-i]=1; }
  for(int r=0;r<4;r++){ nr[r]=0; for(int x=r;x<600;x+=4) if(cb[x]) nr[r]++; }
  // check packed
  for(int r=0;r<4;r++) for(int k=0;k<nr[r];k++) if(!cb[r+4*k]){fprintf(stderr,"not core\n");return 1;}
  for(int k=0;k<NP;k++)acc[k]=0; count=0;
  for(int s0=0;s0<=j;s0++)for(int s1=0;s0+s1<=j;s1++)for(int s2=0;s0+s1+s2<=j;s2++){int s3=j-s0-s1-s2; int s[4]={s0,s1,s2,s3};
    for(int a=0;a<npart[s0];a++)for(int bq=0;bq<npart[s1];bq++)for(int c2=0;c2<npart[s2];c2++)for(int d=0;d<npart[s3];d++){
      int idx[4]={a,bq,c2,d}; char isb[600]; memset(isb,0,sizeof isb); int maxpos=0;
      for(int r=0;r<4;r++){ int *mu=plist[s[r]]+idx[r]*MAXJ; for(int i=0;i<nr[r];i++){ int m= i<MAXJ?mu[i]:0; int lev=(nr[r]-1-i)+m; int pos=r+4*lev; isb[pos]=1; if(pos>maxpos)maxpos=pos; } }
      evalbeta(isb,maxpos);
    }}
  printf("%lld",count); for(int k=0;k<NP;k++)printf(" %llu",acc[k]); printf("\n");
  return 0;
}
