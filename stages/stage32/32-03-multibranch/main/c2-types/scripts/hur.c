// Hurwitz fiber of genus-0 covers P^1->P^1 of degree n, branched over 6 ordered points,
// monodromy at point r = involution with k_r transpositions (k_r=0 allowed), product g1*...*g6 = 1, transitive.
// Computes, for each pair (i<j), the sign of the pure-braid meridian A_ij acting on the fiber
// (classes of tuples up to simultaneous conjugation).  Output: fiber size and e_ij in {0,1}.
// usage: ./hur n k1 k2 k3 k4 k5 k6      (set DUMP=1 to print the fiber tuples instead)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXN 10
typedef struct { uint8_t p[MAXN]; } perm;
static int n;
static perm mul(perm a, perm b){ perm c; for(int x=0;x<n;x++) c.p[x]=b.p[a.p[x]]; return c; } // a then b
static perm inv(perm a){ perm c; for(int x=0;x<n;x++) c.p[a.p[x]]=x; return c; }
static int isid(perm a){ for(int x=0;x<n;x++) if(a.p[x]!=x) return 0; return 1; }
static int ntransp(perm a){ int c=0; for(int x=0;x<n;x++){ if(a.p[x]==x) continue; if(a.p[a.p[x]]!=x) return -1; c++; } return c/2; }
// list involutions with k transpositions
static perm *inv_list[MAXN]; static int inv_cnt[MAXN];
static void gen_inv(int k){
  // recursive pairing
  int cap=1000000; inv_list[k]=malloc(sizeof(perm)*cap); inv_cnt[k]=0;
  perm cur; for(int x=0;x<n;x++) cur.p[x]=x;
  // choose k disjoint pairs, canonical: pairs sorted by first element increasing, first<second
  int used[MAXN]={0};
  void rec(int start,int left){
    if(left==0){ inv_list[k][inv_cnt[k]++]=cur; return; }
    for(int a=start;a<n;a++){ if(used[a]) continue; used[a]=1;
      for(int b=a+1;b<n;b++){ if(used[b]) continue; used[b]=1; cur.p[a]=b; cur.p[b]=a; rec(a+1,left-1); cur.p[a]=a; cur.p[b]=b; used[b]=0; }
      used[a]=0; }
  }
  rec(0,k);
}
#define NG 6
typedef struct { perm g[NG]; } tup;
static int transitive(tup *t){ int seen[MAXN]={0}, q[MAXN], h=0,tl=0; seen[0]=1;q[tl++]=0;
  while(h<tl){int x=q[h++]; for(int r=0;r<NG;r++){int y=t->g[r].p[x]; if(!seen[y]){seen[y]=1;q[tl++]=y;}}} return tl==n; }
// canonical form under simultaneous conjugation
static void canon(tup *t, uint8_t *out){
  uint8_t best[NG*MAXN]; int have=0;
  for(int s=0;s<n;s++){
    int lab[MAXN]; for(int x=0;x<n;x++) lab[x]=-1; int ord[MAXN]; int cnt=0; lab[s]=0; ord[cnt++]=s;
    for(int h=0;h<cnt;h++){ int x=ord[h]; for(int r=0;r<NG;r++){ int y=t->g[r].p[x]; if(lab[y]<0){lab[y]=cnt; ord[cnt++]=y;} } }
    uint8_t cur[NG*MAXN]; int better=!have, decided=!have;
    for(int r=0;r<NG;r++) for(int i=0;i<n;i++){ uint8_t v=lab[t->g[r].p[ord[i]]]; cur[r*n+i]=v;
        if(!decided){ int idx=r*n+i; if(v<best[idx]){better=1;decided=1;} else if(v>best[idx]){better=0;decided=1;} } }
    if(better){ memcpy(best,cur,NG*n); have=1; }
  }
  memcpy(out,best,NG*n);
}
// hash table
static uint8_t *keys; static int *used_; static long hcap, hcnt;
static uint64_t hsh(uint8_t *k){ uint64_t h=1469598103934665603ULL; for(int i=0;i<NG*n;i++){h^=k[i];h*=1099511628211ULL;} return h; }
static long lookup(uint8_t *k, int insert){
  uint64_t h=hsh(k)%hcap;
  while(used_[h]){ if(!memcmp(keys+h*NG*n,k,NG*n)) return used_[h]-1; h=(h+1)%hcap; }
  if(!insert) return -1;
  memcpy(keys+h*NG*n,k,NG*n); used_[h]=++hcnt; return hcnt-1;
}
static long *idx2slot;
static void decode(long id, tup *t){ uint8_t *k=keys+idx2slot[id]*NG*n; for(int r=0;r<NG;r++) for(int i=0;i<n;i++) t->g[r].p[i]=k[r*n+i]; }
static void sig(tup *t,int i){ perm a=t->g[i], b=t->g[i+1]; t->g[i]=mul(mul(a,b),inv(a)); t->g[i+1]=a; }
static void siginv(tup *t,int i){ perm a=t->g[i], b=t->g[i+1]; t->g[i]=b; t->g[i+1]=mul(mul(inv(b),a),b); }
int main(int argc,char**argv){
  n=atoi(argv[1]); int k[NG]; for(int r=0;r<NG;r++) k[r]=atoi(argv[2+r]);
  int s=0; for(int r=0;r<NG;r++) s+=k[r]; if(s!=2*n-2){ printf("RH fails\n"); return 0; }
  for(int r=0;r<NG;r++) if(!inv_list[k[r]]) gen_inv(k[r]);
  hcap=1<<22; keys=malloc(hcap*NG*n); used_=calloc(hcap,sizeof(int)); hcnt=0;
  tup t; perm g1; for(int x=0;x<n;x++) g1.p[x]=x; for(int a=0;a<k[0];a++){ g1.p[2*a]=2*a+1; g1.p[2*a+1]=2*a; }
  t.g[0]=g1; uint8_t key[NG*MAXN];
  perm *L1=inv_list[k[1]],*L2=inv_list[k[2]],*L3=inv_list[k[3]],*L4=inv_list[k[4]];
  // MITM: store products q = g1*g2*g3 by value; then for each (g4,g5,g6) with g4*g5*g6 = q^{-1}
  // implement via hashing on permutation key
  long np3=0; typedef struct {perm q; int a,b;} ent; ent *E=malloc(sizeof(ent)*(long)inv_cnt[k[1]]*inv_cnt[k[2]]);
  for(int a=0;a<inv_cnt[k[1]];a++) for(int b=0;b<inv_cnt[k[2]];b++){ E[np3].q=mul(mul(g1,L1[a]),L2[b]); E[np3].a=a; E[np3].b=b; np3++; }
  // index E by permutation rank
  long fact=1; for(int x=2;x<=n;x++) fact*=x;
  long *head=malloc(sizeof(long)*fact); for(long x=0;x<fact;x++) head[x]=-1; long *nxt=malloc(sizeof(long)*np3);
  long rank(perm q){ long r=0; int used2[MAXN]={0}; for(int x=0;x<n;x++){ int c=0; for(int y=0;y<q.p[x];y++) if(!used2[y]) c++; used2[q.p[x]]=1; r=r*(n-x)+c; } return r; }
  for(long e=0;e<np3;e++){ long r=rank(E[e].q); nxt[e]=head[r]; head[r]=e; }
  perm *L5=inv_list[k[5]];
  for(int c=0;c<inv_cnt[k[3]];c++) for(int d=0;d<inv_cnt[k[4]];d++){ perm r34=mul(L3[c],L4[d]);
    for(int e=0;e<inv_cnt[k[5]];e++){ perm r=mul(r34,L5[e]); perm need=inv(r); long rr=rank(need);
      for(long x=head[rr];x>=0;x=nxt[x]){ t.g[1]=L1[E[x].a]; t.g[2]=L2[E[x].b]; t.g[3]=L3[c]; t.g[4]=L4[d]; t.g[5]=L5[e];
        if(!transitive(&t)) continue; canon(&t,key); lookup(key,1); } } }
  long F=hcnt; idx2slot=malloc(sizeof(long)*F);
  for(long h=0;h<hcap;h++) if(used_[h]) idx2slot[used_[h]-1]=h;
  printf("fiber %ld\n",F);
  if(getenv("DUMP")){ for(long id=0;id<F;id++){ tup u; decode(id,&u); printf("T"); for(int r=0;r<NG;r++){ printf(" "); for(int x=0;x<n;x++) printf("%d",u.g[r].p[x]); } printf("\n"); } return 0; }
  if(F==0) return 0;
  int *img=malloc(sizeof(int)*F); char *vis=malloc(F);
  for(int i=0;i<NG;i++) for(int j=i+1;j<NG;j++){
    for(long id=0;id<F;id++){ tup u; decode(id,&u);
      for(int m=j-1;m>=i+1;m--) sig(&u,m);
      sig(&u,i); sig(&u,i);
      for(int m=i+1;m<=j-1;m++) siginv(&u,m);
      canon(&u,key); long im=lookup(key,0); if(im<0){printf("ERR\n");return 1;} img[id]=im; }
    memset(vis,0,F); long cyc=0; for(long id=0;id<F;id++) if(!vis[id]){ cyc++; long x=id; while(!vis[x]){vis[x]=1;x=img[x];} }
    printf("e %d %d %ld\n",i,j,(F-cyc)&1);
  }
  return 0;
}
