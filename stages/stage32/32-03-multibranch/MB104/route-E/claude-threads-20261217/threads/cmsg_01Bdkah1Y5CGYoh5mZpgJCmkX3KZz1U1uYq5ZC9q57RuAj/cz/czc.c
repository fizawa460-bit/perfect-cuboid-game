// centralizer of symmetric-family monodromy G_Z on a layer (C version of cz.py)
// usage: czc p t0 t1 t2 t3 t4 t5 [seed] ; points [-d,-e,0,e,d,inf], t = #transpositions
// same braid conventions as zfam/brcore.py
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXP 20
typedef unsigned char u8;
static int n, m, T[6];
typedef struct { u8 g[6][MAXP]; } tup;
static void mul(const u8*a,const u8*b,u8*r){ for(int i=0;i<n;i++) r[i]=b[a[i]]; }
static void inv(const u8*a,u8*r){ for(int i=0;i<n;i++) r[a[i]]=i; }
static void bmove(tup*t,int j,int s){
  u8 a[MAXP],b[MAXP],x[MAXP],y[MAXP],ib[MAXP],ia[MAXP];
  memcpy(a,t->g[j],n); memcpy(b,t->g[j+1],n);
  if(s>0){ inv(b,ib); mul(ib,a,x); mul(x,b,y); memcpy(t->g[j],b,n); memcpy(t->g[j+1],y,n); }
  else { inv(a,ia); mul(a,b,x); mul(x,ia,y); memcpy(t->g[j],y,n); memcpy(t->g[j+1],a,n); }
}
typedef struct { int len; int j[64]; int s[64]; } word;
static void wadd(word*w,int j,int s){ w->j[w->len]=j; w->s[w->len]=s; w->len++; }
static word A(int j,int k){ word w; w.len=0;
  for(int i=k-1;i>j;i--) wadd(&w,i,1); wadd(&w,j,1); wadd(&w,j,1);
  for(int i=j+1;i<k;i++) wadd(&w,i,-1); return w; }
static word cat(word a,word b){ for(int i=0;i<b.len;i++) wadd(&a,b.j[i],b.s[i]); return a; }
static word winv(word a){ word w; w.len=0; for(int i=a.len-1;i>=0;i--) wadd(&w,a.j[i],-a.s[i]); return w; }
static void apply(tup*t,const word*w){ for(int i=0;i<w->len;i++) bmove(t,w->j[i],w->s[i]); }
static void canon(const tup*t,tup*r){
  int s0=-1; for(int i=0;i<n;i++) if(t->g[0][i]==i){s0=i;break;}
  int lab[MAXP],order[MAXP],no=0; for(int i=0;i<n;i++) lab[i]=-1;
  lab[s0]=0; order[no++]=s0; int q=0;
  while(q<no){ int x=order[q++]; for(int k=0;k<6;k++){ int y=t->g[k][x]; if(lab[y]<0){lab[y]=no;order[no++]=y;} } }
  for(int k=0;k<6;k++) for(int i=0;i<n;i++) r->g[k][i]=lab[t->g[k][order[i]]];
}
// state storage: 5 perms (6th determined)
static u8 *ST; static long NS=0, CAP=0;
static int32_t *H; static long HC;
static uint64_t hsh(const u8*k){ uint64_t h=1469598103934665603ULL; for(int i=0;i<5*n;i++){h^=k[i];h*=1099511628211ULL;} return h; }
static void enc(const tup*t,u8*k){ for(int a=0;a<5;a++) memcpy(k+a*n,t->g[a],n); }
static void dec(long idx,tup*t){ u8*k=ST+idx*5*n; for(int a=0;a<5;a++) memcpy(t->g[a],k+a*n,n);
  u8 pr[MAXP],x[MAXP]; for(int i=0;i<n;i++) pr[i]=i;
  for(int a=0;a<5;a++){ mul(pr,t->g[a],x); memcpy(pr,x,n);} inv(pr,t->g[5]); }
static long maxN;
static long lookup(const u8*k,int insert){
  uint64_t h=hsh(k); long i=h&(HC-1);
  while(H[i]>=0){ if(!memcmp(ST+(long)H[i]*5*n,k,5*n)) return H[i]; i=(i+1)&(HC-1); }
  if(!insert) return -1;
  if(NS>=CAP){ fprintf(stderr,"cap\n"); exit(1);} memcpy(ST+NS*5*n,k,5*n); H[i]=NS; return NS++;
}
static int ctype_ok(const u8*g,int k){ int f=0; for(int i=0;i<n;i++){ if(g[g[i]]!=i) return 0; if(g[i]==i) f++; } return f==n-2*k; }
static void rinv(int k,u8*a){ int p[MAXP]; for(int i=0;i<n;i++){p[i]=i;a[i]=i;}
  for(int i=n-1;i>0;i--){int j=rand()%(i+1);int t=p[i];p[i]=p[j];p[j]=t;}
  for(int t=0;t<k;t++){int x=p[2*t],y=p[2*t+1];a[x]=y;a[y]=x;} }
static int transitive(const tup*t){ int s[MAXP]={0},st[MAXP],sp=0,c=1; s[0]=1; st[sp++]=0;
  while(sp){int x=st[--sp]; for(int k=0;k<6;k++){int y=t->g[k][x]; if(!s[y]){s[y]=1;c++;st[sp++]=y;}}} return c==n; }
static int *permfrom(const word*w){ int *p=malloc(sizeof(int)*NS); tup t,u; u8 k[5*MAXP];
  for(long i=0;i<NS;i++){ dec(i,&t); apply(&t,w); canon(&t,&u); enc(&u,k); long j=lookup(k,0); if(j<0){fprintf(stderr,"not closed\n");exit(1);} p[i]=(int)j; }
  return p; }
int main(int argc,char**argv){
  n=atoi(argv[1]); m=(n-1)/2; for(int i=0;i<6;i++) T[i]=atoi(argv[2+i]);
  srand(argc>8?atoi(argv[8]):5);
  maxN = argc>9? atol(argv[9]) : 40000000L;
  CAP=maxN; ST=malloc((size_t)CAP*5*n); HC=1; while(HC<2*CAP) HC<<=1; H=malloc(sizeof(int32_t)*HC); memset(H,-1,sizeof(int32_t)*HC);
  tup t,u; long tries=0;
  int J=0; for(int k=1;k<6;k++) if(T[k]>T[J]) J=k;
  while(1){ tries++; for(int k=0;k<6;k++) if(k!=J) rinv(T[k],t.g[k]);
    u8 pr[MAXP],x[MAXP]; for(int i=0;i<n;i++) pr[i]=i; for(int s2=1;s2<6;s2++){ int a=(J+s2)%6; mul(pr,t.g[a],x);memcpy(pr,x,n);} inv(pr,t.g[J]);
    if(ctype_ok(t.g[J],T[J]) && transitive(&t)) break; }
  canon(&t,&u); u8 key[5*MAXP]; enc(&u,key); lookup(key,1);
  word pure[15]; int np=0; for(int j=0;j<6;j++) for(int k=j+1;k<6;k++) pure[np++]=A(j,k);
  for(long q=0;q<NS;q++){ tup a; dec(q,&a);
    for(int w=0;w<np;w++){ tup b=a; apply(&b,&pure[w]); canon(&b,&u); enc(&u,key); lookup(key,1); }
    if((q&0xfffff)==0) fprintf(stderr,"bfs %ld / %ld\n",q,NS);
  }
  long N=NS; int sym = T[1]==T[3];
  printf("p=%d types %d %d %d %d %d %d %s N %ld (tries %ld)\n",n,T[0],T[1],T[2],T[3],T[4],T[5],sym?"sym":"nosym",N,tries); fflush(stdout);
  word X1=cat(A(3,4),A(0,1)); word R; R.len=0; wadd(&R,1,1); wadd(&R,2,1); wadd(&R,1,1);
  int ng; int *G[3]; char*gn[3];
  if(sym){ ng=2; G[0]=permfrom(&X1); gn[0]="X1"; G[1]=permfrom(&R); gn[1]="R"; }
  else { ng=3; word R2=cat(R,R); word RX=cat(cat(R,X1),winv(R)); G[0]=permfrom(&X1); gn[0]="X1"; G[1]=permfrom(&R2); gn[1]="R2"; G[2]=permfrom(&RX); gn[2]="RX1R-"; }
  free(H); free(ST);
  // fixed points of generators
  for(int g=0;g<ng;g++){ long f=0; for(long i=0;i<N;i++) if(G[g][i]==i) f++; printf(" fix %s %ld\n",gn[g],f); }
  // orbits
  int *orb=malloc(sizeof(int)*N); for(long i=0;i<N;i++) orb[i]=-1; int no=0; int *stk=malloc(sizeof(int)*N);
  long osz[4096];
  for(long s=0;s<N;s++){ if(orb[s]>=0) continue; long sp=0,c=1; orb[s]=no; stk[sp++]=s;
    while(sp){ int x=stk[--sp]; for(int g=0;g<ng;g++){ int y=G[g][x]; if(orb[y]<0){orb[y]=no;stk[sp++]=y;c++;} } }
    if(no<4096) osz[no]=c; no++; }
  printf(" G_Z orbits %d:",no); for(int i=0;i<no&&i<20;i++) printf(" %ld",osz[i]); printf("\n"); fflush(stdout);
  // words of length 1..3 for filtering
  if(getenv("HIST")){
    int *Wh=malloc(sizeof(int)*N), *clh=malloc(sizeof(int)*N); long *hist=calloc(N+1,sizeof(long));
    int maxl=atoi(getenv("HIST")); long tot=0; for(int L=1;L<=maxl;L++){ long c=1; for(int k=0;k<L;k++) c*=2*ng; tot+=c; }
    // words over generators and inverses: letters 0..2ng-1, letter g+ng = inverse
    int **Gi=malloc(sizeof(int*)*ng); for(int g=0;g<ng;g++){ Gi[g]=malloc(sizeof(int)*N); for(long i=0;i<N;i++) Gi[g][G[g][i]]=i; }
    for(int L=1;L<=maxl;L++){ long c=1; for(int k=0;k<L;k++) c*=2*ng;
      for(long code=0;code<c;code++){ int let[16]; long cc=code; int bad=0; for(int k=0;k<L;k++){ let[k]=cc%(2*ng); cc/=2*ng; if(k&&((let[k]+ng)%(2*ng)==let[k-1])) bad=1; } if(bad) continue;
        if(getenv("HW")){ char buf[64]; buf[0]=0; for(int k=0;k<L;k++){ char t[8]; sprintf(t,"%s%d",k?",":"",let[k]); strcat(buf,t);} { char key[80], all[256]; sprintf(key,";%s;",buf); sprintf(all,";%s;",getenv("HW")); if(!strstr(all,key)) continue; } }
        for(long i=0;i<N;i++){ int x=i; for(int k=0;k<L;k++) x= let[k]<ng? G[let[k]][x] : Gi[let[k]-ng][x]; Wh[i]=x; }
        for(long i=0;i<=N;i++) hist[i]=0; for(long i=0;i<N;i++) clh[i]=0;
        for(long i=0;i<N;i++){ if(clh[i]) continue; long l=1; int j=Wh[i]; while(j!=i){j=Wh[j];l++;} hist[l]++; j=i; do{clh[j]=1;j=Wh[j];}while(j!=i); }
        int odd=0; for(long e=1;e<=N;e+=2) if(hist[e]&1) odd=1;
        printf(" word"); for(int k=0;k<L;k++) printf(" %s%s",gn[let[k]%ng],let[k]>=ng?"^-1":""); printf(" : %s;",odd?"ODD":"even");
        if(getenv("ALL")){ for(long e=1;e<=N;e++) if(hist[e]) printf(" %ld^%ld",e,hist[e]); } else { int shown=0; for(long e=1;e<=N&&shown<12;e++) if(hist[e]){ printf(" %ld^%ld",e,hist[e]); shown++; } } printf("\n"); fflush(stdout);
      } }
    return 0;
  }
  int nw=ng+ng*ng+ng*ng*ng; int *Wb=malloc(sizeof(int)*N);
  // cycle length arrays computed lazily per word
  int *cl=malloc(sizeof(int)*N); char *cand=malloc(N);
  for(int o=0;o<no;o++){
    long base=-1; for(long i=0;i<N;i++) if(orb[i]==o){base=i;break;}
    long nc=0; for(long i=0;i<N;i++){ cand[i]= orb[i]==o; nc+=cand[i]; }
    for(int w=0;w<nw && nc>1;w++){
      int code=w,len,d[3]; if(code<ng){len=1;d[0]=code;} else if(code<ng+ng*ng){code-=ng;len=2;d[0]=code/ng;d[1]=code%ng;} else {code-=ng+ng*ng;len=3;d[0]=code/(ng*ng);d[1]=(code/ng)%ng;d[2]=code%ng;}
      for(long i=0;i<N;i++){ int x=i; for(int k=0;k<len;k++) x=G[d[k]][x]; Wb[i]=x; }
      int **W=&Wb; w=w; // W[w] -> Wb
#define Wcur Wb
      // cycle lengths
      for(long i=0;i<N;i++) cl[i]=0;
      for(long i=0;i<N;i++){ if(cl[i]) continue; long l=1; int j=Wcur[i]; while(j!=i){j=Wcur[j];l++;} j=i; do{cl[j]=l;j=Wcur[j];}while(j!=i); }
      nc=0; for(long i=0;i<N;i++){ if(cand[i] && cl[i]!=cl[base]) cand[i]=0; nc+=cand[i]; }
    }
    // verify
    long cent=0; int *c=malloc(sizeof(int)*N);
    for(long y=0;y<N;y++){ if(!cand[y]) continue;
      for(long i=0;i<N;i++) c[i]=-1; c[base]=y; long sp=0; stk[sp++]=base; int ok=1; long cnt=1;
      while(sp&&ok){ int x=stk[--sp]; for(int g=0;g<ng;g++){ int a=G[g][x], b=G[g][c[x]]; if(c[a]<0){c[a]=b;stk[sp++]=a;cnt++;} else if(c[a]!=b){ok=0;break;} } }
      if(ok){ // check bijective on orbit
        char*seen=calloc(N,1); for(long i=0;i<N;i++) if(orb[i]==o){ if(c[i]<0||seen[c[i]]){ok=0;break;} seen[c[i]]=1; } free(seen); }
      if(ok) cent++;
    }
    free(c);
    printf(" orbit %d size %ld candidates %ld centralizer order %ld\n",o,(o<4096?osz[o]:-1L),nc,cent); fflush(stdout);
    if(o>=8){ printf(" (more orbits skipped)\n"); break; }
  }
  return 0;
}
