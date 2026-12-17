// sums over lambda with given 4-core of sgn2 * c^e * H_odd / H_4^2 mod P, for |lambda|=n
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64; typedef __int128 i128;
static u64 P;
static u64 mm(u64 a,u64 b){return (u64)((unsigned __int128)a*b%P);}
static u64 pw(u64 a,u64 e){u64 r=1;while(e){if(e&1)r=mm(r,a);a=mm(a,a);e>>=1;}return r;}
// partitions storage
#define MAXJ 26
int npart[MAXJ+1]; int *parts[MAXJ+1]; // each partition stored as MAXJ ints (padded 0)
void genparts(){
  for(int n=0;n<=MAXJ;n++){
    // count via recursion
    int cap=1; for(int i=0;i<n;i++)cap*=2; if(cap>3000000)cap=3000000; // upper bound on p(n) for n<=26 is 2436
    parts[n]=malloc(sizeof(int)*MAXJ*5000); npart[n]=0;
    int a[MAXJ+1]; // generate partitions in nonincreasing order iteratively
    // simple recursive via stack
    int k; 
    if(n==0){memset(parts[0],0,sizeof(int)*MAXJ);npart[0]=1;continue;}
    // algorithm: start with (n)
    int len=1; a[0]=n;
    while(1){
      int *dst=parts[n]+MAXJ*npart[n]; memset(dst,0,sizeof(int)*MAXJ); for(int i=0;i<len;i++)dst[i]=a[i]; npart[n]++;
      // next partition (reverse lexicographic)
      int rem=0; while(len>0 && a[len-1]==1){rem++;len--;}
      if(len==0)break;
      a[len-1]--; rem++; int v=a[len-1];
      while(rem>0){int t=rem<v?rem:v; a[len++]=t; rem-=t;}
    }
  }
}
int main(int argc,char**argv){
  // args: P n core... (core as string like "3" or "111" or "-" for empty) withc
  P=strtoull(argv[1],0,10); int n=atoi(argv[2]); const char*cs=argv[3]; int withc=atoi(argv[4]);
  genparts();
  int core[8]; int cl=0; if(cs[0]!='-') for(int i=0;cs[i];i++) core[cl++]=cs[i]-'0';
  int cs_sz=0; for(int i=0;i<cl;i++)cs_sz+=core[i];
  int j=(n-cs_sz)/4; if((n-cs_sz)%4){printf("0\n");return 0;}
  int K=j+3; int L=4*K;
  // core beta set
  char occ0[4*64]; memset(occ0,0,sizeof occ0);
  for(int i=0;i<L;i++){int lam=i<cl?core[i]:0; occ0[lam+L-1-i]=1;}
  int nr[4]={0,0,0,0}; for(int b=0;b<L+8;b++) if(occ0[b]) nr[b%4]++;
  // check flush
  for(int r=0;r<4;r++) for(int i=0;i<nr[r];i++) if(!occ0[4*i+r]){fprintf(stderr,"not flush\n");return 1;}
  u64 tot=0; long cnt=0;
  int B=L+4*j+8; char occ[512];
  for(int s0=0;s0<=j;s0++)for(int s1=0;s0+s1<=j;s1++)for(int s2=0;s0+s1+s2<=j;s2++){int s3=j-s0-s1-s2;
   int sz[4]={s0,s1,s2,s3};
   for(int i0=0;i0<npart[s0];i0++)for(int i1=0;i1<npart[s1];i1++)for(int i2=0;i2<npart[s2];i2++)for(int i3=0;i3<npart[s3];i3++){
    int idx[4]={i0,i1,i2,i3}; memset(occ,0,B+4);
    for(int r=0;r<4;r++){int *mu=parts[sz[r]]+MAXJ*idx[r]; for(int i=0;i<nr[r];i++){int pos=(nr[r]-1-i)+(i<MAXJ?mu[i]:0); occ[4*pos+r]=1;}}
    // hooks
    u64 Ho=1,H4=1; long long c=0; int row=0; int nb=0;
    for(int b=B-1;b>=0;b--) if(occ[b]){ int gaps=0; for(int e=b-1;e>=0;e--){ if(!occ[e]){int h=b-e; if(h&1)Ho=mm(Ho,h); else if(h%4==0)H4=mm(H4,h);} }
        // part length
        int lam=b-(L-1-row); if(lam>0) c+= (long long)lam*(lam-1)/2 - (long long)row*lam; row++; }
    // sgn2
    char o2[512]; memcpy(o2,occ,B+4); int sg=0; int moved=1;
    while(moved){moved=0; for(int b=2;b<B;b++) if(o2[b]&&!o2[b-2]){ if(o2[b-1])sg^=1; o2[b]=0;o2[b-2]=1;moved=1;} }
    u64 inv=pw(H4,P-2); u64 t=mm(Ho,mm(inv,inv));
    if(withc){ long long cc=c%(long long)P; if(cc<0)cc+=P; t=mm(t,(u64)cc);}  
    if(sg) t=(P-t)%P; tot=(tot+t)%P; cnt++;
   }}
  printf("%llu %ld\n",tot,cnt); return 0;
}
