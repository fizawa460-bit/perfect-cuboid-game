// Enumerate all legs (genus-0 tuples of involutions, product 1, transitive) of degree n for one type,
// up to simultaneous conjugation, and classify Mon.
// usage: ./legs n k1 ... k6   (order irrelevant; zeros dropped).  Writes primitive-uncertified tuples to stdout lines "P ..."
// Method: g1 fixed; g2 runs over C(g1)-orbit reps on its class (|S12| = |C(g1) cap C(g2)|);
// remaining via meet-in-the-middle table.  Each tuple contributes |C(Mon)|/|S12| classes (exact class count),
// and 1/|S12| to sum_classes 1/|Aut| (= Ncon/n!, independent check).
// Mon classification per tuple:
//  cert: a word h in the gens has a power that is a single p-cycle, p prime, n/2<p<=n-3  => transitive+p-cycle => primitive; Jordan => Mon >= A_n.
//  else: block-system check (exact); imprimitive -> counted by set of minimal-block sizes; primitive -> dumped for exact Schreier-Sims (python).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXN 12
typedef struct { uint8_t p[MAXN]; } perm;
static int n, r;
static perm mul(perm a, perm b){ perm c; for(int x=0;x<n;x++) c.p[x]=b.p[a.p[x]]; return c; }
static perm inv(perm a){ perm c; for(int x=0;x<n;x++) c.p[a.p[x]]=x; return c; }
static long fact[MAXN+1];
static long rank(perm q){ long rr=0; int used2[MAXN]={0}; for(int x=0;x<n;x++){ int c=0; for(int y=0;y<q.p[x];y++) if(!used2[y]) c++; used2[q.p[x]]=1; rr=rr*(n-x)+c; } return rr; }
static perm *L[7]; static int Lc[7];
static perm cur; static int usedv[MAXN];
static perm *outl; static int outc;
static void rec(int start,int left){
  if(left==0){ outl[outc++]=cur; return; }
  for(int a=start;a<n;a++){ if(usedv[a]) continue; usedv[a]=1;
    for(int b=a+1;b<n;b++){ if(usedv[b]) continue; usedv[b]=1; cur.p[a]=b; cur.p[b]=a; rec(a+1,left-1); cur.p[a]=a; cur.p[b]=b; usedv[b]=0; }
    usedv[a]=0; }
}
static void gen_inv(int k, perm **lst, int *cnt){
  outl=malloc(sizeof(perm)*200000); outc=0; for(int x=0;x<n;x++) cur.p[x]=x; memset(usedv,0,sizeof usedv); rec(0,k); *lst=outl; *cnt=outc;
}
static int isprime(int p){ if(p<2) return 0; for(int d=2;d*d<=p;d++) if(p%d==0) return 0; return 1; }
static int primes[8], np_;
static int cert(perm *g){
  // deterministic pseudo-random walk
  uint64_t s=88172645463325252ULL; perm h=g[0]; int last=0;
  for(int step=0; step<120; step++){
    s^=s<<13; s^=s>>7; s^=s<<17; int j=(int)(s%(uint64_t)r); if(j==last) j=(j+1)%r; last=j; h=mul(h,g[j]);
    int seen[MAXN]={0}, len[MAXN], nc=0;
    for(int x=0;x<n;x++) if(!seen[x]){ int l=0,y=x; while(!seen[y]){seen[y]=1;y=h.p[y];l++;} len[nc++]=l; }
    for(int q=0;q<np_;q++){ int p=primes[q]; int best=0,cnt=0;
      for(int c=0;c<nc;c++){ int v=0,l=len[c]; while(l%p==0){v++;l/=p;} if(v>best){best=v;cnt=1;} else if(v==best&&v>0) cnt++; }
      if(best>0 && cnt==1) return 1; }
  }
  return 0;
}
static int transitive(perm *g){ int seen[MAXN]={0}, q[MAXN], h=0,tl=0; seen[0]=1;q[tl++]=0;
  while(h<tl){int x=q[h++]; for(int j=0;j<r;j++){int y=g[j].p[x]; if(!seen[y]){seen[y]=1;q[tl++]=y;}}} return tl==n; }
static int centsize(perm *g){ // |C_{S_n}(Mon)| for transitive Mon
  int order[MAXN], from[MAXN], via[MAXN], seen[MAXN]={0}, cnt=0; order[cnt++]=0; seen[0]=1; from[0]=-1;
  for(int h=0;h<cnt;h++){int x=order[h]; for(int j=0;j<r;j++){int y=g[j].p[x]; if(!seen[y]){seen[y]=1; from[y]=x; via[y]=j; order[cnt++]=y;}}}
  int c=0;
  for(int t=0;t<n;t++){ int phi[MAXN]; phi[0]=t; for(int h=1;h<n;h++){int y=order[h]; phi[y]=g[via[y]].p[phi[from[y]]];}
    int ok=1; for(int j=0;j<r&&ok;j++) for(int x=0;x<n;x++) if(phi[g[j].p[x]]!=g[j].p[phi[x]]){ok=0;break;}
    c+=ok; }
  return c;
}
static int blockmask(perm *g){ // bitmask of sizes of minimal blocks containing {0,x}, sizes<n
  int mask=0;
  for(int x=1;x<n;x++){
    int par[MAXN]; for(int a=0;a<n;a++) par[a]=a;
    #define F(a) ({int _a=(a); while(par[_a]!=_a) _a=par[_a]; _a;})
    int ra=F(0), rb=F(x); par[ra]=rb; int changed=1;
    while(changed){ changed=0;
      for(int j=0;j<r;j++) for(int a=0;a<n;a++){ int b=F(a); if(b==a) continue; // a and its root b in same class
        int u=F(g[j].p[a]), v=F(g[j].p[b]); if(u!=v){ par[u]=v; changed=1; } } }
    int sz=0, r0=F(0); for(int a=0;a<n;a++) if(F(a)==r0) sz++;
    if(sz<n) mask|=1<<sz;
  }
  return mask;
}
int main(int argc,char**argv){
  n=atoi(argv[1]); int kk[6], ks[6]; r=0; int sum=0;
  for(int j=0;j<6;j++){ kk[j]=atoi(argv[2+j]); sum+=kk[j]; if(kk[j]>0) ks[r++]=kk[j]; }
  if(sum!=2*n-2){ fprintf(stderr,"RH fails\n"); return 1; }
  fact[0]=1; for(int x=1;x<=n;x++) fact[x]=fact[x-1]*x;
  np_=0; for(int p=2;p<=n-3;p++) if(isprime(p) && 2*p>n) primes[np_++]=p;
  // class sizes; sort ks descending by class size: g1,g2 = largest, then table pair, then loop
  for(int j=0;j<r;j++) gen_inv(ks[j],&L[j],&Lc[j]);
  // order: indices sorted by class size descending
  int idx[6]; for(int j=0;j<r;j++) idx[j]=j;
  for(int a=0;a<r;a++) for(int b=a+1;b<r;b++) if(Lc[idx[b]]>Lc[idx[a]]){int t=idx[a];idx[a]=idx[b];idx[b]=t;}
  // positions: P1=idx0,P2=idx1, table = next two largest (r>=5), loop = rest
  int pos[6]; int nk[6]; perm *PL[6]; int PC[6];
  if(r==6){ int o[6]={idx[0],idx[1],idx[4],idx[5],idx[2],idx[3]}; memcpy(pos,o,sizeof o); }
  else if(r==5){ int o[5]={idx[0],idx[1],idx[4],idx[2],idx[3]}; memcpy(pos,o,sizeof(int)*5); }
  else { int o[4]={idx[0],idx[1],idx[2],idx[3]}; memcpy(pos,o,sizeof(int)*4); }
  for(int j=0;j<r;j++){ nk[j]=ks[pos[j]]; PL[j]=L[pos[j]]; PC[j]=Lc[pos[j]]; }
  perm g1=PL[0][0]; // canonical (01)(23)...
  // centralizer of g1: all perms commuting -- enumerate via brute force over S_n would be too big; build directly
  int k1=nk[0]; long csz=1; for(int a=1;a<=k1;a++) csz*=2*a; csz*=fact[n-2*k1];
  perm *C=malloc(sizeof(perm)*csz); long cc=0;
  { // pairs P_a=(2a,2a+1), fixed points 2k1..n-1
    int m=n-2*k1; int pp[MAXN], fp[MAXN];
    for(int a=0;a<k1;a++) pp[a]=a; for(int a=0;a<m;a++) fp[a]=a;
    // iterate permutations of pairs (heap via next_permutation), flips, perms of fixed
    int done1=0; for(int a=0;a<k1;a++) pp[a]=a;
    while(!done1){
      for(int fl=0; fl<(1<<k1); fl++){
        for(int a=0;a<m;a++) fp[a]=a; int done2=0;
        while(!done2){ perm s; for(int a=0;a<k1;a++){ int f=(fl>>a)&1; s.p[2*a]=2*pp[a]+f; s.p[2*a+1]=2*pp[a]+1-f; }
          for(int a=0;a<m;a++) s.p[2*k1+a]=2*k1+fp[a]; C[cc++]=s;
          int i=m-2; while(i>=0&&fp[i]>fp[i+1]) i--; if(i<0) done2=1; else { int j=m-1; while(fp[j]<fp[i]) j--; int t=fp[i];fp[i]=fp[j];fp[j]=t; for(int a=i+1,b=m-1;a<b;a++,b--){t=fp[a];fp[a]=fp[b];fp[b]=t;} } }
      }
      int i=k1-2; while(i>=0&&pp[i]>pp[i+1]) i--; if(i<0) done1=1; else { int j=k1-1; while(pp[j]<pp[i]) j--; int t=pp[i];pp[i]=pp[j];pp[j]=t; for(int a=i+1,b=k1-1;a<b;a++,b--){t=pp[a];pp[a]=pp[b];pp[b]=t;} }
    }
  }
  if(cc!=csz){ fprintf(stderr,"centralizer size mismatch %ld %ld\n",cc,csz); return 1; }
  // index map for class of g2
  int32_t *ix=malloc(sizeof(int32_t)*fact[n]); memset(ix,0xff,sizeof(int32_t)*fact[n]);
  for(int a=0;a<PC[1];a++) ix[rank(PL[1][a])]=a;
  char *vis=calloc(PC[1],1);
  // MITM table on last two positions (r>=5): pairs (A,B) with A in PL[r-2], B in PL[r-1]
  int32_t *start=NULL; uint16_t *ea=NULL,*eb=NULL;
  if(r>=5){ long NP=(long)PC[r-2]*PC[r-1]; start=calloc(fact[n]+1,sizeof(int32_t)); ea=malloc(2*NP); eb=malloc(2*NP);
    long *rk=malloc(sizeof(long)*NP); long e=0;
    for(int a=0;a<PC[r-2];a++) for(int b=0;b<PC[r-1];b++){ rk[e]=rank(mul(PL[r-2][a],PL[r-1][b])); start[rk[e]+1]++; e++; }
    for(long x=0;x<fact[n];x++) start[x+1]+=start[x];
    int32_t *fill=malloc(sizeof(int32_t)*fact[n]); memcpy(fill,start,sizeof(int32_t)*fact[n]); e=0;
    for(int a=0;a<PC[r-2];a++) for(int b=0;b<PC[r-1];b++){ long q=fill[rk[e]]++; ea[q]=a; eb[q]=b; e++; }
    free(rk); free(fill); }
  // involution class index for r==4 check
  int32_t *ix4=NULL; if(r==4){ ix4=malloc(sizeof(int32_t)*fact[n]); memset(ix4,0xff,sizeof(int32_t)*fact[n]); for(int a=0;a<PC[3];a++) ix4[rank(PL[3][a])]=a; }
  double classes=0, invaut=0, An=0, Sn=0, imp=0, primu=0; double impm[1<<MAXN]; memset(impm,0,sizeof impm);
  long tuples=0, nreps=0;
  perm g[6]; g[0]=g1;
  for(int a=0;a<PC[1];a++){ if(vis[a]) continue; nreps++;
    long orb=0; for(long c=0;c<csz;c++){ perm s=C[c]; perm y=mul(mul(inv(s),PL[1][a]),s); int b=ix[rank(y)]; if(!vis[b]){vis[b]=1;orb++;} }
    long s12=csz/orb; g[1]=PL[1][a];
    perm w=inv(mul(g1,g[1]));
    // enumerate completions
    #define HANDLE() do{ tuples++; if(transitive(g)){ int cz=centsize(g); classes+=(double)cz/s12; invaut+=1.0/s12; double wt=(double)cz/s12; \
        if(np_>0 && cert(g)){ int odd=0; for(int j=0;j<r;j++) if(nk[j]&1) odd=1; if(odd) Sn+=wt; else An+=wt; } \
        else { int bm=blockmask(g); if(bm){ imp+=wt; impm[bm]+=wt; } else { primu+=wt; printf("P %ld %d",s12,cz); for(int j=0;j<r;j++){ printf(" "); for(int x=0;x<n;x++) printf("%x",g[j].p[x]); } printf("\n"); } } } }while(0)
    if(r==6){ for(int c=0;c<PC[2];c++){ perm wc=mul(inv(PL[2][c]),w); for(int d=0;d<PC[3];d++){ perm need=mul(inv(PL[3][d]),wc); long q=rank(need);
          for(long e=start[q];e<start[q+1];e++){ g[2]=PL[2][c]; g[3]=PL[3][d]; g[4]=PL[4][ea[e]]; g[5]=PL[5][eb[e]]; HANDLE(); } } } }
    else if(r==5){ for(int c=0;c<PC[2];c++){ perm need=mul(inv(PL[2][c]),w); long q=rank(need);
          for(long e=start[q];e<start[q+1];e++){ g[2]=PL[2][c]; g[3]=PL[3][ea[e]]; g[4]=PL[4][eb[e]]; HANDLE(); } } }
    else { for(int c=0;c<PC[2];c++){ perm need=mul(inv(PL[2][c]),w); int b=ix4[rank(need)]; if(b<0) continue; g[2]=PL[2][c]; g[3]=PL[3][b]; HANDLE(); } }
  }
  fprintf(stderr,"S n=%d k=",n); for(int j=0;j<6;j++) fprintf(stderr,"%d",kk[j]);
  fprintf(stderr," reps=%ld tuples=%ld classes=%.4f invaut=%.4f An=%.4f Sn=%.4f imprim=%.4f primuncert=%.4f",nreps,tuples,classes,invaut,An,Sn,imp,primu);
  for(int m=1;m<(1<<MAXN);m++) if(impm[m]>0){ fprintf(stderr," blk{"); for(int s=1;s<n;s++) if(m>>s&1) fprintf(stderr,"%d,",s); fprintf(stderr,"}=%.4f",impm[m]); }
  fprintf(stderr,"\n");
  return 0;
}
