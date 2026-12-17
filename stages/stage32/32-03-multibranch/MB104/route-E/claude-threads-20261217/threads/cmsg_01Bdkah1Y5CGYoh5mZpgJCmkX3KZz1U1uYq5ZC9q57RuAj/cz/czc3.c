// memory-saving version of czc.c: each state = 5 involution ranks (20 bytes), generator perms go to disk
// usage: czc2 p t0..t5 seed cap tmpdir
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXP 20
typedef unsigned char u8;
static int n, T[6];
typedef struct { u8 g[6][MAXP]; } tup;
static uint32_t F[MAXP+2][MAXP];
static uint32_t f(int a,int t){ if(t<0||2*t>a) return 0; return F[a][t]; }
static void mul(const u8*a,const u8*b,u8*r){ for(int i=0;i<n;i++) r[i]=b[a[i]]; }
static void inv(const u8*a,u8*r){ for(int i=0;i<n;i++) r[a[i]]=i; }
static uint32_t rnk(const u8*g,int t){ int R[MAXP],nr=n; for(int i=0;i<n;i++) R[i]=i; uint32_t r=0;
  while(nr>0){ int x=R[0];
    if(g[x]==x){ for(int i=0;i<nr-1;i++) R[i]=R[i+1]; nr--; continue; }
    int y=g[x], j=-1; for(int i=1;i<nr;i++) if(R[i]==y){ j=i-1; break; }
    r += f(nr-1,t) + (uint32_t)j*f(nr-2,t-1);
    int k=0; for(int i=1;i<nr;i++) if(R[i]!=y) R[k++]=R[i]; nr-=2; t--; }
  return r; }
static void unrnk(uint32_t r,int t,u8*g){ int R[MAXP],nr=n; for(int i=0;i<n;i++) R[i]=i;
  while(nr>0){ int x=R[0]; uint32_t a=f(nr-1,t);
    if(r<a){ g[x]=x; for(int i=0;i<nr-1;i++) R[i]=R[i+1]; nr--; continue; }
    r-=a; uint32_t b=f(nr-2,t-1); int j=r/b; r%=b; int y=R[1+j]; g[x]=y; g[y]=x;
    int k=0; for(int i=1;i<nr;i++) if(R[i]!=y) R[k++]=R[i]; nr-=2; t--; } }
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
static uint32_t *ST; static long NS=0, CAP=0; static int32_t *H; static long HC;
static void enc(const tup*t,uint32_t*k){ for(int a=0;a<5;a++) k[a]=rnk(t->g[a],T[a]); }
static void dec(long idx,tup*t){ uint32_t*k=ST+idx*5; for(int a=0;a<5;a++) unrnk(k[a],T[a],t->g[a]);
  u8 pr[MAXP],x[MAXP]; for(int i=0;i<n;i++) pr[i]=i; for(int a=0;a<5;a++){ mul(pr,t->g[a],x); memcpy(pr,x,n);} inv(pr,t->g[5]); }
static uint64_t hsh(const uint32_t*k){ uint64_t h=1469598103934665603ULL; for(int i=0;i<5;i++){ h^=k[i]; h*=1099511628211ULL; h^=h>>29; } return h; }
static long lookup(const uint32_t*k,int insert){
  long i=hsh(k)&(HC-1);
  while(1){ int32_t h=__atomic_load_n(&H[i],__ATOMIC_ACQUIRE);
    if(h==-1){ if(!insert) return -1;
      if(__sync_bool_compare_and_swap(&H[i],-1,-2)){ long idx=__sync_fetch_and_add(&NS,1); if(idx>=CAP){ fprintf(stderr,"cap\n"); exit(1);} memcpy(ST+idx*5,k,20); __atomic_store_n(&H[i],(int32_t)idx,__ATOMIC_RELEASE); return idx; }
      continue; }
    if(h==-2) continue;
    if(!memcmp(ST+(long)h*5,k,20)) return h; i=(i+1)&(HC-1); } }
static int ctype_ok(const u8*g,int k){ int fx=0; for(int i=0;i<n;i++){ if(g[g[i]]!=i) return 0; if(g[i]==i) fx++; } return fx==n-2*k; }
static void rinv(int k,u8*a){ int p[MAXP]; for(int i=0;i<n;i++){p[i]=i;a[i]=i;}
  for(int i=n-1;i>0;i--){int j=rand()%(i+1);int t=p[i];p[i]=p[j];p[j]=t;}
  for(int t=0;t<k;t++){int x=p[2*t],y=p[2*t+1];a[x]=y;a[y]=x;} }
static int transitive(const tup*t){ int s[MAXP]={0},st[MAXP],sp=0,c=1; s[0]=1; st[sp++]=0;
  while(sp){int x=st[--sp]; for(int k=0;k<6;k++){int y=t->g[k][x]; if(!s[y]){s[y]=1;c++;st[sp++]=y;}}} return c==n; }
static char tmpd[256];
static void permfile(const word*w,const char*name){ char fn[400]; sprintf(fn,"%s/%s.bin",tmpd,name); FILE*fp=fopen(fn,"wb");
  long CH=1<<22; int32_t *buf=malloc(4*CH);
  for(long s0=0;s0<NS;s0+=CH){ long e=s0+CH; if(e>NS) e=NS;
    #pragma omp parallel for schedule(dynamic,1024)
    for(long i=s0;i<e;i++){ tup t,u; uint32_t k[5]; dec(i,&t); apply(&t,w); canon(&t,&u); enc(&u,k); long j=lookup(k,0); if(j<0){fprintf(stderr,"not closed\n");exit(1);} buf[i-s0]=(int32_t)j; }
    fwrite(buf,4,e-s0,fp); }
  free(buf); fclose(fp); }
static int32_t* loadperm(const char*name,long N){ char fn[400]; sprintf(fn,"%s/%s.bin",tmpd,name); FILE*fp=fopen(fn,"rb"); int32_t*p=malloc(4*N);
  if(fread(p,4,N,fp)!=(size_t)N){ fprintf(stderr,"read\n"); exit(1);} fclose(fp); return p; }
#define BG(b,i) ((b[(i)>>3]>>((i)&7))&1)
#define BS(b,i) (b[(i)>>3]|=(1<<((i)&7)))
int main(int argc,char**argv){
  n=atoi(argv[1]); for(int i=0;i<6;i++) T[i]=atoi(argv[2+i]);
  srand(atoi(argv[8])); CAP=atol(argv[9]); strcpy(tmpd,argv[10]);
  for(int a=0;a<=MAXP+1;a++) for(int t=0;t<MAXP;t++){ if(t==0) F[a][t]=1; else if(2*t>a) F[a][t]=0; else F[a][t]= f(a-1,t) + (a>=2? (uint32_t)(a-1)*f(a-2,t-1):0); }
  ST=malloc((size_t)CAP*20); HC=1; while(HC<CAP+CAP/4) HC<<=1; if(getenv("HCBITS")) HC=1L<<atoi(getenv("HCBITS")); H=malloc(4*HC); memset(H,-1,4*HC);
  tup t,u; long tries=0; int J=0; for(int k=1;k<6;k++) if(T[k]>T[J]) J=k;
  while(1){ tries++; for(int k=0;k<6;k++) if(k!=J) rinv(T[k],t.g[k]);
    u8 pr[MAXP],x[MAXP]; for(int i=0;i<n;i++) pr[i]=i; for(int s2=1;s2<6;s2++){ int a=(J+s2)%6; mul(pr,t.g[a],x);memcpy(pr,x,n);} inv(pr,t.g[J]);
    if(ctype_ok(t.g[J],T[J]) && transitive(&t)) break; }
  // check rank roundtrip
  { tup v; for(int a=0;a<6;a++){ unrnk(rnk(t.g[a],T[a]),T[a],v.g[a]); if(memcmp(v.g[a],t.g[a],n)){ fprintf(stderr,"rank bug\n"); exit(1);} } }
  canon(&t,&u); uint32_t key[5]; enc(&u,key); lookup(key,1);
  word pure[15]; int np=0; for(int j=0;j<6;j++) for(int k=j+1;k<6;k++) pure[np++]=A(j,k);
  long q0=0;
  while(q0<NS){ long q1=NS; if(q1-q0>4000000) q1=q0+4000000;
    #pragma omp parallel for schedule(dynamic,1024)
    for(long q=q0;q<q1;q++){ tup a,b,uu; uint32_t kk[5]; dec(q,&a);
      for(int w=0;w<np;w++){ b=a; apply(&b,&pure[w]); canon(&b,&uu); enc(&uu,kk); lookup(kk,1); } }
    q0=q1; fprintf(stderr,"bfs %ld / %ld\n",q0,NS); }
  long N=NS; int sym = T[1]==T[3];
  printf("p=%d types %d %d %d %d %d %d %s N %ld (tries %ld)\n",n,T[0],T[1],T[2],T[3],T[4],T[5],sym?"sym":"nosym",N,tries); fflush(stdout);
  word X1=cat(A(3,4),A(0,1)); word R; R.len=0; wadd(&R,1,1); wadd(&R,2,1); wadd(&R,1,1);
  int ng; char*gn[3];
  if(sym){ ng=2; permfile(&X1,"g0"); gn[0]="X1"; permfile(&R,"g1"); gn[1]="R"; }
  else { ng=3; word R2=cat(R,R); word RX=cat(cat(R,X1),winv(R)); permfile(&X1,"g0"); gn[0]="X1"; permfile(&R2,"g1"); gn[1]="R2"; permfile(&RX,"g2"); gn[2]="RX1R-"; }
  free(H); free(ST); fprintf(stderr,"perms written\n");
  int32_t *G[3]; char nm[8]; for(int g=0;g<ng;g++){ sprintf(nm,"g%d",g); G[g]=loadperm(nm,N); }
  for(int g=0;g<ng;g++){ long fx=0; for(long i=0;i<N;i++) if(G[g][i]==i) fx++; printf(" fix %s %ld\n",gn[g],fx); }
  u8 *orb=malloc(N); memset(orb,255,N); int32_t *stk=malloc(4*N); int no=0; long osz[256];
  for(long s=0;s<N;s++){ if(orb[s]!=255) continue; if(no>=254){ printf(" too many orbits\n"); return 0; } long sp=0,c=1; orb[s]=no; stk[sp++]=s;
    while(sp){ int x=stk[--sp]; for(int g=0;g<ng;g++){ int y=G[g][x]; if(orb[y]==255){orb[y]=no;stk[sp++]=y;c++;} } }
    osz[no]=c; no++; }
  printf(" G_Z orbits %d:",no); for(int i=0;i<no&&i<20;i++) printf(" %ld",osz[i]); printf("\n"); fflush(stdout);
  int nw=ng+ng*ng+ng*ng*ng; u8 *cand=malloc(N); u8 *vis=malloc(N/8+1); int32_t *c=malloc(4*N);
  for(int o=0;o<no&&o<9;o++){
    long base=-1; for(long i=0;i<N;i++) if(orb[i]==o){base=i;break;}
    long nc=0; for(long i=0;i<N;i++){ cand[i]= orb[i]==o; nc+=cand[i]; }
    for(int w=0;w<nw && nc>1;w++){
      int code=w,len,d[3]; if(code<ng){len=1;d[0]=code;} else if(code<ng+ng*ng){code-=ng;len=2;d[0]=code/ng;d[1]=code%ng;} else {code-=ng+ng*ng;len=3;d[0]=code/(ng*ng);d[1]=(code/ng)%ng;d[2]=code%ng;}
#define WAP(x) ({ int _x=(x); for(int _k=0;_k<len;_k++) _x=G[d[_k]][_x]; _x; })
      long bl=1; { int j=WAP(base); while(j!=base){ j=WAP(j); bl++; } }
      memset(vis,0,N/8+1);
      for(long i=0;i<N;i++){ if(BG(vis,i)) continue; long l=1; int j=WAP((int)i); while(j!=i){ j=WAP(j); l++; }
        j=i; do{ BS(vis,j); if(l!=bl) cand[j]=0; j=WAP(j);}while(j!=i); }
      nc=0; for(long i=0;i<N;i++) nc+=cand[i];
    }
    long cent=0;
    for(long y=0;y<N;y++){ if(!cand[y]) continue;
      for(long i=0;i<N;i++) c[i]=-1; c[base]=y; long sp=0; stk[sp++]=base; int ok=1;
      while(sp&&ok){ int x=stk[--sp]; for(int g=0;g<ng;g++){ int a=G[g][x], b=G[g][c[x]]; if(c[a]<0){c[a]=b;stk[sp++]=a;} else if(c[a]!=b){ok=0;break;} } }
      if(ok){ memset(vis,0,N/8+1); for(long i=0;i<N;i++) if(orb[i]==o){ if(c[i]<0||BG(vis,c[i])){ok=0;break;} BS(vis,c[i]); } }
      if(ok) cent++;
    }
    printf(" orbit %d size %ld candidates %ld centralizer order %ld\n",o,osz[o],nc,cent); fflush(stdout);
  }
  return 0;
}
