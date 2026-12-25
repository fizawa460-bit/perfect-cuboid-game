// exact B&B prover: sum mu_i * cnt_i >= 0 on integer points of region minus wall-interior points
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
typedef __int128 I;
typedef struct { I n, d; } Q;
static inline unsigned long long gcd64(unsigned long long a,unsigned long long b){ if(!a) return b; if(!b) return a; int sh=__builtin_ctzll(a|b); a>>=__builtin_ctzll(a); do{ b>>=__builtin_ctzll(b); if(a>b){unsigned long long t=a;a=b;b=t;} b-=a; }while(b); return a<<sh; }
static I gcd128(I a, I b){ if(a<0)a=-a; if(b<0)b=-b;
  while(b){ if((a>>64)==0 && (b>>64)==0) return (I)gcd64((unsigned long long)a,(unsigned long long)b); I t=a%b;a=b;b=t;} return a; }
static I LIM;
static void ovf(){ fprintf(stderr,"OVERFLOW\n"); exit(3); }
static Q mk(I n, I d){ if(d<0){n=-n;d=-d;} if(n==0){ Q z={0,1}; return z; } I g=(d==1)?1:gcd128(n,d); if(g>1){n/=g;d/=g;} if(n>LIM||n<-LIM||d>LIM) ovf(); Q r={n,d}; return r; }
static Q qi(long long x){ Q r={x,1}; return r; }
static Q qadd(Q a,Q b){ if(a.d==1&&b.d==1) return mk(a.n+b.n,1); if(a.d==b.d) return mk(a.n+b.n,a.d); return mk(a.n*b.d+b.n*a.d, a.d*b.d); }
static Q qsub(Q a,Q b){ if(a.d==1&&b.d==1) return mk(a.n-b.n,1); if(a.d==b.d) return mk(a.n-b.n,a.d); return mk(a.n*b.d-b.n*a.d, a.d*b.d); }
static Q qmul(Q a,Q b){ return mk(a.n*b.n, a.d*b.d); }
static Q qdiv(Q a,Q b){ return mk(a.n*b.d, a.d*b.n); }
static int qsgn(Q a){ return (a.n>0)-(a.n<0); }
static int qcmp(Q a,Q b){ return qsgn(qsub(a,b)); }
#define MAXV 8
#define MAXC 1200
int NV;
typedef struct { Q c[MAXV+1]; } F;   // affine form: sum c[i]x_i + c[NV]
typedef struct { Q a[MAXV]; Q b; } Cn;  // a.x <= b
// ---------- LP: minimize c.x s.t. A x <= b, x free. ret 0 opt,1 inf,2 unb
static Q LX[MAXV];
static Q T[MAXC+2][2*MAXV+2*MAXC+2]; static int basis[MAXC+2];
static int lp_min(const Q*c, Cn*cs, int m, Q*val){
  int n=NV, N=2*n+m, na=0; int art[MAXC]; int isart[MAXC]={0};
  for(int i=0;i<m;i++){ if(qsgn(cs[i].b)<0){isart[i]=1;art[na++]=i;} }
  int W=N+na;
  static Cn CK[MAXC]; static int CKm=-1, CKinf=0, CKm2=0, CWc=0; static int Cbasis[MAXC+2];
  static Q CT[MAXC+2][2*MAXV+MAXC+2];
  int cached=0;
  if(na && CKm==m){ int same=1;
    for(int i=0;i<m&&same;i++){ if(memcmp(&CK[i].b,&cs[i].b,sizeof(Q))) same=0; for(int j=0;j<n&&same;j++) if(memcmp(&CK[i].a[j],&cs[i].a[j],sizeof(Q))) same=0; }
    if(same){ if(CKinf) return 1; cached=1; m=CKm2; for(int i=0;i<m;i++){ memcpy(T[i],CT[i],sizeof(Q)*(CWc+1)); basis[i]=Cbasis[i]; } } }
  if(!cached) for(int i=0;i<m;i++){
    int sg=isart[i]?-1:1;
    for(int j=0;j<W+1;j++) T[i][j]=qi(0);
    for(int j=0;j<n;j++){ T[i][j]=sg>0?cs[i].a[j]:qsub(qi(0),cs[i].a[j]); T[i][n+j]=qsub(qi(0),T[i][j]); }
    T[i][2*n+i]=qi(sg); T[i][W]= sg>0?cs[i].b:qsub(qi(0),cs[i].b);
  }
  int k=0; if(!cached) for(int i=0;i<m;i++){ if(isart[i]){ T[i][N+k]=qi(1); basis[i]=N+k; k++; } else basis[i]=2*n+i; }
  // objective arrays
  static Q obj[2*MAXV+2*MAXC+2];
  int Wc=cached?CWc:W; int m0=m;
  for(int phase=(na&&!cached?1:2); phase<=2; phase++){
    if(phase==1){ for(int j=0;j<W;j++) obj[j]=qi(j>=N?1:0); }
    else {
      if(na && !cached){ // check feasibility
        Q s=qi(0); for(int i=0;i<m;i++) if(basis[i]>=N) s=qadd(s,T[i][Wc]);
        if(qsgn(s)>0){ CKm=m0; for(int i=0;i<m0;i++) CK[i]=cs[i]; CKinf=1; return 1; }
        for(int i=0;i<m;i++) if(basis[i]>=N){
          for(int j=0;j<N;j++) if(qsgn(T[i][j])){ // pivot i,j
            Q pv=T[i][j]; for(int jj=0;jj<=Wc;jj++) if(T[i][jj].n) T[i][jj]=qdiv(T[i][jj],pv);
            for(int r=0;r<m;r++) if(r!=i && qsgn(T[r][j])){ Q f=T[r][j]; for(int jj=0;jj<=Wc;jj++) if(T[i][jj].n) T[r][jj]=qsub(T[r][jj],qmul(f,T[i][jj])); }
            basis[i]=j; break; }
        }
        // drop rows whose basis is still artificial (redundant), then drop artificial columns
        { int w=0; for(int i=0;i<m;i++){ if(basis[i]>=N) continue; if(w!=i){ for(int jj=0;jj<=Wc;jj++) T[w][jj]=T[i][jj]; basis[w]=basis[i]; } w++; } m=w; }
        for(int i=0;i<m;i++){ T[i][N]=T[i][Wc]; }
        Wc=N;
        CKm=m0; for(int i=0;i<m0;i++) CK[i]=cs[i]; CKinf=0; CKm2=m; CWc=Wc;
        for(int i=0;i<m;i++){ memcpy(CT[i],T[i],sizeof(Q)*(Wc+1)); Cbasis[i]=basis[i]; }
      }
      for(int j=0;j<n;j++){ obj[j]=c[j]; obj[n+j]=qsub(qi(0),c[j]); }
      for(int j=2*n;j<Wc;j++) obj[j]=qi(0);
    }
    int Wn=(phase==1)?W:Wc;
    static char INB[2*MAXV+2*MAXC+2];
    for(int it=0;it<10000;it++){
      int pc=-1;
      memset(INB,0,Wn+1); for(int i=0;i<m;i++) if(basis[i]<=Wn) INB[basis[i]]=1;
      for(int j=0;j<Wn;j++){
        if(INB[j]) continue;
        Q rc=obj[j]; for(int i=0;i<m;i++) if(qsgn(T[i][j])&&qsgn(obj[basis[i]])) rc=qsub(rc,qmul(obj[basis[i]],T[i][j]));
        if(qsgn(rc)<0){pc=j;break;}
      }
      if(pc<0) break;
      int pr=-1; Q best={0,1};
      for(int i=0;i<m;i++) if(qsgn(T[i][pc])>0){ Q q=qdiv(T[i][Wn],T[i][pc]); if(pr<0||qcmp(q,best)<0||(qcmp(q,best)==0&&basis[i]<basis[pr])){best=q;pr=i;} }
      if(pr<0){ if(phase==2) return 2; else { fprintf(stderr,"phase1 unb?\n"); exit(4);} }
      Q pv=T[pr][pc]; for(int jj=0;jj<=Wn;jj++) if(T[pr][jj].n) T[pr][jj]=qdiv(T[pr][jj],pv);
      for(int r=0;r<m;r++) if(r!=pr && qsgn(T[r][pc])){ Q f=T[r][pc]; for(int jj=0;jj<=Wn;jj++) if(T[pr][jj].n) T[r][jj]=qsub(T[r][jj],qmul(f,T[pr][jj])); }
      basis[pr]=pc;
    }
    if(phase==1 && na==0) continue;
  }
  Q v=qi(0); for(int i=0;i<m;i++) if(basis[i]<Wc && qsgn(obj[basis[i]])) v=qadd(v,qmul(obj[basis[i]],T[i][Wc]));
  for(int j=0;j<n;j++){ Q p=qi(0),q=qi(0); for(int i=0;i<m;i++){ if(basis[i]==j) p=T[i][Wc]; if(basis[i]==n+j) q=T[i][Wc]; } LX[j]=qsub(p,q); }
  *val=v; return 0;
}
// helpers on forms
static int minf(Cn*node,int m,F*g,Q*out){ Q c[MAXV]; for(int i=0;i<NV;i++)c[i]=g->c[i]; Q v; int st=lp_min(c,node,m,&v); if(st==0){*out=qadd(v,g->c[NV]);} return st; }
static int maxf(Cn*node,int m,F*g,Q*out){ Q c[MAXV]; for(int i=0;i<NV;i++)c[i]=qsub(qi(0),g->c[i]); Q v; int st=lp_min(c,node,m,&v); if(st==0){*out=qsub(g->c[NV],v);} return st; }
static int feas(Cn*node,int m){ Q c[MAXV]; for(int i=0;i<NV;i++)c[i]=qi(0); Q v; return lp_min(c,node,m,&v)!=1; }
static Cn ge(F*g,Q v){ Cn r; for(int i=0;i<NV;i++) r.a[i]=qsub(qi(0),g->c[i]); r.b=qsub(g->c[NV],v); return r; } // g>=v
static Cn le(F*g,Q v){ Cn r; for(int i=0;i<NV;i++) r.a[i]=g->c[i]; r.b=qsub(v,g->c[NV]); return r; }  // g<=v
static F fadd(F a,F b,Q m){ F r; for(int i=0;i<=NV;i++) r.c[i]=qadd(a.c[i],qmul(m,b.c[i])); return r; }
// terms
typedef struct { int nb; F b[16]; int kind[16]; Q fr[16]; } BL;
typedef struct { long long mu; int typ; int nc; F *conds; BL L,U; } Term;
int NT; Term *TT; Cn DOM[64]; int ND; F WALL[16]; int NW;
static F readform(FILE*f){ long long d; fscanf(f,"%lld",&d); F g; for(int i=0;i<=NV;i++){ long long x; fscanf(f,"%lld",&x); g.c[i]=mk(x,d);} return g; }
static void readbl(FILE*f,BL*b){ char tag[4]; int n; fscanf(f,"%s %d",tag,&n); b->nb=n; for(int i=0;i<n;i++){ int k; long long fn,fd; fscanf(f,"%d %lld %lld",&k,&fn,&fd); b->kind[i]=k; b->fr[i]=mk(fn,fd); b->b[i]=readform(f);} }
long long nodes=0, leaves=0, bad=0, axis2d=0; int FINDONE=1;
static F resolveB(BL*bl,int i,int lower){ F b=bl->b[i]; Q z=qi(0);
  if(bl->kind[i]==1 && lower){ b.c[NV]=qsub(b.c[NV],bl->fr[i]); } // floor upper bound -> lower count
  if(bl->kind[i]==2 && lower){ b.c[NV]=qadd(b.c[NV],bl->fr[i]); } // ceil lower bound
  (void)z; return b; }
static int ax_ge1(Cn*node,int m,int v){ F g; for(int i=0;i<=NV;i++) g.c[i]=qi(i==v); Q o; int st=minf(node,m,&g,&o); return st==0 && qcmp(o,qi(1))>=0; }
static void rec(Cn*node,int m,int*lst,int nl,Q base,int depth);
/* checkpoint / resume: the DFS is deterministic, so the path of child indices identifies the position */
static int CUR[4096]; static int RPATH[4096]; static int RLEN=-1; static int RS_ON=0; static const char*CKPT=0; static time_t LASTSAVE=0;
static void save_ckpt(int depth){
  if(!CKPT) return; char tmp[4096]; snprintf(tmp,sizeof tmp,"%s.tmp",CKPT); FILE*f=fopen(tmp,"w"); if(!f) return;
  fprintf(f,"%lld %lld %lld %lld %d",nodes,leaves,bad,axis2d,depth); for(int i=0;i<depth;i++) fprintf(f," %d",CUR[i]); fprintf(f,"\n"); fclose(f); rename(tmp,CKPT); }
static int start_k(int depth){ if(RS_ON && depth<RLEN) return RPATH[depth]; RS_ON=0; return 0; }
static void branch2(Cn*node,int m,Cn c1,Cn c2,int*lst,int nl,Q base,int depth){
  Cn cs[2]={c1,c2};
  for(int k=start_k(depth);k<2;k++){ CUR[depth]=k; node[m]=cs[k]; if(feas(node,m+1)) rec(node,m+1,lst,nl,base,depth+1); RS_ON=0; if(FINDONE&&bad) return; }
}
static void branch3(Cn*node,int m,F*h,int*lst,int nl,Q base,int depth){
  for(int k=start_k(depth);k<3;k++){ CUR[depth]=k;
    if(k==0){ node[m]=ge(h,qi(1)); if(feas(node,m+1)) rec(node,m+1,lst,nl,base,depth+1); }
    if(k==1){ node[m]=le(h,qi(-1)); if(feas(node,m+1)) rec(node,m+1,lst,nl,base,depth+1); }
    if(k==2){ node[m]=ge(h,qi(0)); node[m+1]=le(h,qi(0)); if(feas(node,m+2)) rec(node,m+2,lst,nl,base,depth+1); }
    RS_ON=0; }
}
static int onwall_any(Cn*node,int m){ for(int w=0;w<NW;w++){ Q a,b; if(minf(node,m,&WALL[w],&a)==0 && maxf(node,m,&WALL[w],&b)==0 && qsgn(a)==0 && qsgn(b)==0) return 1;} return 0; }
static int BXLO_ok[MAXV],BXHI_ok[MAXV]; static Q BXLO[MAXV],BXHI[MAXV];
static void compute_box(Cn*node,int m){ for(int j=0;j<NV;j++){ F g; for(int i=0;i<=NV;i++) g.c[i]=qi(i==j); Q a; BXLO_ok[j]=(minf(node,m,&g,&a)==0); if(BXLO_ok[j]) BXLO[j]=a; BXHI_ok[j]=(maxf(node,m,&g,&a)==0); if(BXHI_ok[j]) BXHI[j]=a; } }
// box min of g (sound lower bound of min over polytope); returns 0 if finite
static int boxmin(F*g,Q*out){ Q v=g->c[NV]; for(int j=0;j<NV;j++){ int sg=qsgn(g->c[j]); if(!sg) continue; if(sg>0){ if(!BXLO_ok[j]) return 1; v=qadd(v,qmul(g->c[j],BXLO[j])); } else { if(!BXHI_ok[j]) return 1; v=qadd(v,qmul(g->c[j],BXHI[j])); } } *out=v; return 0; }
static int boxmax(F*g,Q*out){ Q v=g->c[NV]; for(int j=0;j<NV;j++){ int sg=qsgn(g->c[j]); if(!sg) continue; if(sg>0){ if(!BXHI_ok[j]) return 1; v=qadd(v,qmul(g->c[j],BXHI[j])); } else { if(!BXLO_ok[j]) return 1; v=qadd(v,qmul(g->c[j],BXLO[j])); } } *out=v; return 0; }
static long long NOINT=0; static int UNDD=1100, FRACD=1150; static long long MAXBAD=0;
static void bail(void){ if(MAXBAD && bad>MAXBAD){ printf("nodes %lld leaves %lld bad %lld axis2d %lld noint %lld MAXBAD\n",nodes,leaves,bad,axis2d,NOINT); fflush(stdout); exit(3);} }
static I fldiv(I a,I b){ I q=a/b; if((a%b!=0)&&((a<0)!=(b<0))) q--; return q; }
static int cg_empty(Cn*node,int m){ static Cn R[MAXC]; int k=0;
  for(int i=0;i<m;i++){ I den=1; for(int j=0;j<NV;j++){ I dd=node[i].a[j].d; den=den/gcd128(den,dd)*dd; }
    I ai[MAXV]; I g=0; for(int j=0;j<NV;j++){ ai[j]=node[i].a[j].n*(den/node[i].a[j].d); g=gcd128(g,ai[j]); }
    if(g==0){ R[k++]=node[i]; continue; }
    I bn=node[i].b.n*den, bd=node[i].b.d; I fb=fldiv(bn,bd*g);
    for(int j=0;j<NV;j++) R[k].a[j]=mk(ai[j]/g,1); R[k].b=mk(fb,1); k++; }
  return !feas(R,k); }
static void rec(Cn*node,int m,int*lst,int nl,Q base,int depth){
  nodes++; if(nodes%5000==0){ fprintf(stderr,"nodes %lld leaves %lld depth %d nl %d m %d\n",nodes,leaves,depth,nl,m); }
  if(CKPT && !RS_ON && nodes%200==0){ time_t now=time(0); if(now-LASTSAVE>=60){ save_ckpt(depth); LASTSAVE=now; } }
  if(m>MAXC-10){ fprintf(stderr,"too deep\n"); bad++; return; }
  int *nlst=malloc(sizeof(int)*(nl+1)); int nn=0;
  F acc; for(int i=0;i<=NV;i++) acc.c[i]=qi(0); acc.c[NV]=base;
  Q nbase=base;
  F undpos_g; int has_und=0; int und_is_pair=0; F undpair;
  compute_box(node,m);
  for(int ii=0;ii<nl;ii++){
    int ent=lst[ii]; int tix=ent&0xFFFFF; int fACT=(ent>>30)&1, fVAL=(ent>>29)&1, cL=(ent>>20)&15, cU=(ent>>24)&15;
    Term*t=&TT[tix]; int st=1; F ug; // 1 act, 0 inactive, 2 und
    if(t->typ==1 && fACT && fVAL){ F val=fadd(resolveB(&t->U,cU,(t->mu>0)),resolveB(&t->L,cL,(t->mu>0)),qi(-1)); val.c[NV]=qadd(val.c[NV],qi(1)); acc=fadd(acc,val,qi(t->mu)); nlst[nn++]=ent; continue; }
    if(!fACT) for(int c=0;c<t->nc;c++){ Q a; if(boxmin(&t->conds[c],&a)==0 && qcmp(a,qi(1))>=0) continue; Q b0; if(boxmax(&t->conds[c],&b0)==0 && qsgn(b0)<=0){ st=0; break; }
      int s1=minf(node,m,&t->conds[c],&a); if(s1==0 && qcmp(a,qi(1))>=0) continue;
      Q b; int s2=maxf(node,m,&t->conds[c],&b); if(s2==0 && qsgn(b)<=0){ st=0; break; } st=2; ug=t->conds[c]; break; }
    if(st==0) continue;
    if(st==2){
      if(t->mu>0){ if(!has_und){undpos_g=ug;has_und=1;und_is_pair=0;} nlst[nn++]=ent; continue; }
      // END undecided: branch; children get remaining (current ii.. plus kept)
      for(int k=ii;k<nl;k++) nlst[nn++]=lst[k];
      Cn c1=ge(&ug,qi(1)), c2=le(&ug,qi(0));
      // base for children: nbase (active indicators so far removed)
      branch2(node,m,c1,c2,nlst,nn,nbase,depth); free(nlst); return;
    }
    if(t->typ==0){ nbase=qadd(nbase,qi(t->mu)); acc.c[NV]=qadd(acc.c[NV],qi(t->mu)); continue; }
    if(t->typ==2){
      if(t->mu>0){ continue; }
      // END on wall
      if(onwall_any(node,m)){
        for(int q=0;q<2;q++){ F g0; for(int i=0;i<=NV;i++) g0.c[i]=qi(i==q); Q bb; if(maxf(node,m,&g0,&bb)==0 && qsgn(bb)<=0){ axis2d++; free(nlst); return; } }
        int v=-1; for(int q=0;q<2;q++) if(!ax_ge1(node,m,q)){v=q;break;}
        if(v<0){ free(nlst); return; }  // wall interior: excluded
        F g; for(int i=0;i<=NV;i++) g.c[i]=qi(i==v);
        for(int k=ii;k<nl;k++) nlst[nn++]=lst[k];
        branch2(node,m,ge(&g,qi(1)),le(&g,qi(0)),nlst,nn,nbase,depth); free(nlst); return;
      }
      for(int w=0;w<NW;w++){ Q a,b; int s1=minf(node,m,&WALL[w],&a), s2=maxf(node,m,&WALL[w],&b);
        if((s1!=0||qsgn(a)<=0)&&(s2!=0||qsgn(b)>=0)){ for(int k=ii;k<nl;k++) nlst[nn++]=lst[k]; branch3(node,m,&WALL[w],nlst,nn,nbase,depth); free(nlst); return; } }
      fprintf(stderr,"2D END not on wall\n"); bad++; free(nlst); return;
    }
    // count term
    int lower=(t->mu>0);
    int iL=-1,iU=-1; F d; int needbr=0;
    BL*L=&t->L,*U=&t->U;
    for(int i=0;i<L->nb && iL<0;i++){ int ok=1; F li=resolveB(L,i,lower);
      for(int j=0;j<L->nb&&ok;j++) if(j!=i){ F lj=resolveB(L,j,lower); F df=fadd(li,lj,qi(-1)); Q a; int s=minf(node,m,&df,&a); if(!(s==0&&qsgn(a)>=0)) ok=0; }
      if(ok) iL=i; }
    if(iL<0){ // find straddling pair
      for(int i=0;i<L->nb&&!needbr;i++) for(int j=i+1;j<L->nb&&!needbr;j++){ F df=fadd(resolveB(L,i,lower),resolveB(L,j,lower),qi(-1)); Q a,b; int s1=minf(node,m,&df,&a),s2=maxf(node,m,&df,&b); if((s1!=0||qsgn(a)<0)&&(s2!=0||qsgn(b)>0)){d=df;needbr=1;} }
      if(!needbr) iL=0; }
    if(!needbr){
      for(int i=0;i<U->nb && iU<0;i++){ int ok=1; F ui=resolveB(U,i,lower);
        for(int j=0;j<U->nb&&ok;j++) if(j!=i){ F uj=resolveB(U,j,lower); F df=fadd(uj,ui,qi(-1)); Q a; int s=minf(node,m,&df,&a); if(!(s==0&&qsgn(a)>=0)) ok=0; }
        if(ok) iU=i; }
      if(iU<0){ for(int i=0;i<U->nb&&!needbr;i++) for(int j=i+1;j<U->nb&&!needbr;j++){ F df=fadd(resolveB(U,i,lower),resolveB(U,j,lower),qi(-1)); Q a,b; int s1=minf(node,m,&df,&a),s2=maxf(node,m,&df,&b); if((s1!=0||qsgn(a)<0)&&(s2!=0||qsgn(b)>0)){d=df;needbr=1;} }
        if(!needbr) iU=0; }
    }
    F val;
    if(!needbr){ val=fadd(resolveB(U,iU,lower),resolveB(L,iL,lower),qi(-1)); val.c[NV]=qadd(val.c[NV],qi(1));
      Q a,b; int s1=minf(node,m,&val,&a); if(s1==0 && qsgn(a)>=0){ acc=fadd(acc,val,qi(t->mu)); nlst[nn++]=tix|(1<<30)|(1<<29)|(iL<<20)|(iU<<24); continue; }
      int s2=maxf(node,m,&val,&b); if(s2==0 && qsgn(b)<=0){ continue; }
      d=val; needbr=1; }
    if(t->mu>0){ if(!has_und){ undpos_g=d; has_und=1; und_is_pair=1; } nlst[nn++]=tix|(1<<30); continue; }
    for(int k=ii;k<nl;k++) nlst[nn++]=lst[k];
    branch2(node,m,ge(&d,qi(0)),le(&d,qi(0)),nlst,nn,nbase,depth); free(nlst); return;
  }
  // leaf check
  Q mn; int s=minf(node,m,&acc,&mn);
  if(s==0 && qsgn(mn)>=0){ leaves++; free(nlst); return; }
  if(has_und && depth<UNDD){
    if(und_is_pair) branch2(node,m,ge(&undpos_g,qi(0)),le(&undpos_g,qi(0)),nlst,nn,nbase,depth);
    else branch2(node,m,ge(&undpos_g,qi(1)),le(&undpos_g,qi(0)),nlst,nn,nbase,depth);
    free(nlst); return; }
  // wall exclusion
  for(int w=0;w<NW;w++){ Q a,b; int s1=minf(node,m,&WALL[w],&a), s2=maxf(node,m,&WALL[w],&b);
    int z=(s1==0&&s2==0&&qsgn(a)==0&&qsgn(b)==0);
    if(z){ int v=-1; for(int q=0;q<2;q++) if(!ax_ge1(node,m,q)){v=q;break;}
      if(v<0){ free(nlst); return; }
      F g; for(int i=0;i<=NV;i++) g.c[i]=qi(i==v);
      branch2(node,m,ge(&g,qi(1)),le(&g,qi(0)),nlst,nn,nbase,depth); free(nlst); return; }
    if((s1!=0||qsgn(a)<=0)&&(s2!=0||qsgn(b)>=0)){ branch3(node,m,&WALL[w],nlst,nn,nbase,depth); free(nlst); return; }
  }
  if(cg_empty(node,m)){ NOINT++; leaves++; free(nlst); return; }
  { Q mv; int st0=minf(node,m,&acc,&mv); if(st0==2){ Q zz[MAXV]; for(int j=0;j<NV;j++) zz[j]=qi(0); Q vv; lp_min(zz,node,m,&vv); st0=0; }
    if(st0==0 && depth<FRACD){ int fi=-1; for(int j=0;j<NV;j++) if(LX[j].d!=1){fi=j;break;}
      if(fi>=0){ I fl=LX[fi].n/LX[fi].d; if(LX[fi].n<0 && LX[fi].n%LX[fi].d) fl--; F g; for(int i=0;i<=NV;i++) g.c[i]=qi(i==fi);
        branch2(node,m,le(&g,mk(fl,1)),ge(&g,mk(fl+1,1)),nlst,nn,nbase,depth); free(nlst); return; } } }
  { Q mv; int st=minf(node,m,&acc,&mv); fprintf(stderr,"st %d mv %lld/%lld X",st,(long long)mv.n,(long long)mv.d); for(int j=0;j<NV;j++) fprintf(stderr," %lld/%lld",(long long)LX[j].n,(long long)LX[j].d); fprintf(stderr,"\nACC"); for(int j=0;j<=NV;j++) fprintf(stderr," %.6g",(double)acc.c[j].n/(double)acc.c[j].d); fprintf(stderr,"\n"); }
  bad++;
  { const I B=((I)1)<<62; int ovf=0; for(int i=0;i<m;i++){ for(int j=0;j<NV;j++){ Q q=node[i].a[j]; if(q.n>B||q.n<-B||q.d>B) ovf=1; } if(node[i].b.n>B||node[i].b.n<-B||node[i].b.d>B) ovf=1; }
    if(ovf){ fprintf(stderr,"BAD leaf OVERFLOW (row entries exceed 64 bits)\n"); printf("leaf print overflow\n"); fflush(stdout); exit(4);} }
  fprintf(stderr,"BAD leaf depth %d m %d\n",depth,m);
  for(int i=0;i<m;i++){ for(int j=0;j<NV;j++) fprintf(stderr,"%lld/%lld ",(long long)node[i].a[j].n,(long long)node[i].a[j].d); fprintf(stderr,"<= %lld/%lld\n",(long long)node[i].b.n,(long long)node[i].b.d); }
  free(nlst); bail();
}
int main(int argc,char**argv){ if(getenv("UNDD")) UNDD=atoi(getenv("UNDD")); if(getenv("FRACD")) FRACD=atoi(getenv("FRACD")); if(getenv("MAXBAD")) MAXBAD=atoll(getenv("MAXBAD"));
  LIM=((I)1)<<100;
  FILE*f=fopen(argv[1],"r"); char tag[16]; int n;
  fscanf(f,"%s %d",tag,&NV);
  fscanf(f,"%s %d",tag,&ND); for(int i=0;i<ND;i++){ F g=readform(f); for(int j=0;j<NV;j++) DOM[i].a[j]=g.c[j]; DOM[i].b=g.c[NV]; }
  fscanf(f,"%s %d",tag,&NW); for(int i=0;i<NW;i++) WALL[i]=readform(f);
  fscanf(f,"%s %d",tag,&NT); TT=calloc(NT,sizeof(Term));
  for(int t=0;t<NT;t++){ long long mu; int typ,nc; fscanf(f,"%s %lld %d %d",tag,&mu,&typ,&nc); TT[t].mu=mu; TT[t].typ=typ; TT[t].nc=nc; TT[t].conds=malloc(sizeof(F)*(nc+1));
    for(int c=0;c<nc;c++) TT[t].conds[c]=readform(f);
    if(typ==1){ readbl(f,&TT[t].L); readbl(f,&TT[t].U); } }
  if(argc>2) FINDONE=atoi(argv[2]);
  CKPT=getenv("CKPT");
  if(CKPT){ FILE*cf=fopen(CKPT,"r"); if(cf){ int d; if(fscanf(cf,"%lld %lld %lld %lld %d",&nodes,&leaves,&bad,&axis2d,&d)==5){ for(int i=0;i<d;i++) fscanf(cf,"%d",&RPATH[i]); RLEN=d; RS_ON=1; fprintf(stderr,"resume depth %d nodes %lld leaves %lld\n",d,nodes,leaves);} fclose(cf);} }
  // extra region constraints from argv? (none)
  static Cn node[MAXC+4]; for(int i=0;i<ND;i++) node[i]=DOM[i];
  int *lst=malloc(sizeof(int)*NT); int nl=0;
  for(int t=0;t<NT;t++){ // prefilter
    int m=ND; for(int c=0;c<TT[t].nc;c++) node[m++]=ge(&TT[t].conds[c],qi(1));
    if(feas(node,m)) lst[nl++]=t; }
  fprintf(stderr,"terms %d after prefilter %d\n",NT,nl);
  rec(node,ND,lst,nl,qi(0),0);
  if(CKPT) remove(CKPT);
  printf("nodes %lld leaves %lld bad %lld axis2d %lld noint %lld\n",nodes,leaves,bad,axis2d,NOINT);
  return bad?1:0;
}
