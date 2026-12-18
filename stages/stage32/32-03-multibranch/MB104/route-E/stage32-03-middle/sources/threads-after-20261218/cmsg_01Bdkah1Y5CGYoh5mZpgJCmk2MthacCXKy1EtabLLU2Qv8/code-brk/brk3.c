// core-(1) brackets: S[n][mono] = sum over (nu0,nu1), |nu0|+|nu1|=n, of w * a^i b^j c0^k c1^l  mod P
// w = Odd(lambda)^2 / (2^{2n} H(nu0)^2 H(nu1)^2)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64; typedef int64_t i64;
static u64 P=2147483647ULL;
static u64 mulm(u64 a,u64 b){return (a*b)%P;}
static u64 powm(u64 a,u64 e){u64 r=1;a%=P;while(e){if(e&1)r=mulm(r,a);a=mulm(a,a);e>>=1;}return r;}
static u64 md(i64 x){i64 r=x%(i64)P;if(r<0)r+=P;return (u64)r;}
typedef struct{int size;int len;int *parts;i64 content;i64 csq;u64 invH;int nb0,ng0,nb1,ng1;int *b0,*g0,*b1,*g1;} Part;
Part *PT;int NP=0,CAP=0;int NMAX;int *start,*cnt;
int WLO,WHI;int CORE=1;
void addpart(int *mu,int l,int size){
  if(NP==CAP){CAP=CAP?2*CAP:1024;PT=realloc(PT,CAP*sizeof(Part));}
  Part *p=&PT[NP++];p->size=size;p->len=l;p->parts=malloc(sizeof(int)*(l+1));
  i64 c=0;for(int i=0;i<l;i++){p->parts[i]=mu[i];for(int j=0;j<mu[i];j++)c+=j-i;}
  p->content=c;{i64 q=0;for(int i=0;i<l;i++)for(int j=0;j<mu[i];j++)q+=(i64)(j-i)*(j-i);p->csq=q;}
  // hook product
  u64 H=1;
  for(int i=0;i<l;i++)for(int j=0;j<mu[i];j++){int arm=mu[i]-j-1;int leg=0;for(int k=i+1;k<l&&mu[k]>j;k++)leg++;H=mulm(H,arm+leg+1);}
  p->invH=powm(H,P-2);
  // beads in window [WLO,WHI] for charge C=1 (res0) and C=-1 (res1)
  int W=WHI-WLO+1;
  for(int r=0;r<2;r++){
    int C=CORE?(r==0?1:-1):0;char *isb=calloc(W,1);
    for(int j=1;;j++){int bv=(j<=l?mu[j-1]:0)-j+C;if(bv<WLO)break;if(bv<=WHI)isb[bv-WLO]=1;}
    int nb=0,ng=0;int *bb=malloc(sizeof(int)*W),*gg=malloc(sizeof(int)*W);
    for(int x=0;x<W;x++){if(isb[x])bb[nb++]=x+WLO;else gg[ng++]=x+WLO;}
    if(r==0){p->nb0=nb;p->ng0=ng;p->b0=bb;p->g0=gg;}else{p->nb1=nb;p->ng1=ng;p->b1=bb;p->g1=gg;}
    free(isb);
  }
}
int mu[200];
void gen(int rem,int maxp,int l,int size){
  if(rem==0){addpart(mu,l,size);return;}
  for(int k=(rem<maxp?rem:maxp);k>=1;k--){mu[l]=k;gen(rem-k,k,l+1,size);}
}
int main(int argc,char**argv){
  NMAX=atoi(argv[1]); if(argc>2)P=strtoull(argv[2],0,10); if(argc>3)CORE=atoi(argv[3]);
  WLO=-NMAX-4;WHI=NMAX+2;
  start=malloc(sizeof(int)*(NMAX+1));cnt=malloc(sizeof(int)*(NMAX+1));
  for(int s=0;s<=NMAX;s++){start[s]=NP;gen(s,s,0,s);cnt[s]=NP-start[s];}
  int span=2*(WHI-WLO)+4;u64 *oddt=malloc(sizeof(u64)*(span+1));
  // read polynomials: file argv[4]: first line T; then for each poly: K then K lines num den i j k l m o
  FILE *fp=fopen(argv[4],"r");int T;fscanf(fp,"%d",&T);int K[64];u64 cf[64][128];int ex[64][128][6];
  for(int t=0;t<T;t++){fscanf(fp,"%d",&K[t]);for(int u=0;u<K[t];u++){long long nu,de;fscanf(fp,"%lld %lld",&nu,&de);cf[t][u]=mulm(md(nu),powm(md(de),P-2));for(int z=0;z<6;z++)fscanf(fp,"%d",&ex[t][u][z]);}}
  fclose(fp);
  for(int n=0;n<=NMAX;n++){
    u64 S[64]={0};int NM=T;
    u64 inv4n=powm(powm(4,n),P-2);
    for(int a=0;a<=n;a++){int b=n-a;
      for(int x=start[a];x<start[a]+cnt[a];x++){Part *p0=&PT[x];
        for(int y=start[b];y<start[b]+cnt[b];y++){Part *p1=&PT[y];
          u64 O=1;
          // bead res0 (p0->b0) vs gap res1 (p1->g1): gamma<beta, diff 2(beta-gamma)-1
          for(int u=0;u<p0->nb0;u++){int be=p0->b0[u];for(int v=0;v<p1->ng1;v++){int ga=p1->g1[v];if(ga>=be)break;O=O*(u64)(2*(be-ga)-1)%P;}}
          // bead res1 (p1->b1) vs gap res0 (p0->g0): gamma<=beta, diff 2(beta-gamma)+1
          for(int u=0;u<p1->nb1;u++){int be=p1->b1[u];for(int v=0;v<p0->ng0;v++){int ga=p0->g0[v];if(ga>be)break;O=O*(u64)(2*(be-ga)+1)%P;}}
          u64 w=mulm(mulm(O,O),mulm(inv4n,mulm(mulm(p0->invH,p0->invH),mulm(p1->invH,p1->invH))));
          u64 v[6]={a%P,b%P,md(p0->content),md(p1->content),md(p0->csq),md(p1->csq)};u64 pw[6][5];
          for(int z=0;z<6;z++){pw[z][0]=1;for(int e=1;e<5;e++)pw[z][e]=mulm(pw[z][e-1],v[z]);}
          for(int t=0;t<T;t++){u64 acc=0;for(int u=0;u<K[t];u++){u64 x=cf[t][u];for(int z=0;z<6;z++)x=mulm(x,pw[z][ex[t][u][z]]);acc+=x;}acc%=P;S[t]=(S[t]+mulm(w,acc))%P;}
        }}}
    printf("%d",n);for(int m=0;m<NM;m++)printf(" %llu",(unsigned long long)S[m]);printf("\n");fflush(stdout);
  }
}
