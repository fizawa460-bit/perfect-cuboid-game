// generic evaluator: total Delta (sum over structures) at points. usage: fevn ev.txt NX < points(NX ints)
// counts lattice points with up to 3 free variables by brute loops over outer vars and arithmetic count for innermost
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long L;
#define MX 8
typedef struct{ int g,start; L w; int nf; int nk[3]; int nc; L cons[2][MX+1]; int ny; L den[10],need[10],f[10][MX+1],cf[10][3]; } Ev;
Ev *E; int NE, NX;
static L fl(L a,L b){ L q=a/b; if((a%b!=0)&&((a<0)!=(b<0))) q--; return q; }
static L ce(L a,L b){ return -fl(-a,b); }
// count k[v..nf-1] given fixed k[0..v-1]; R[e] = base - sum fixed
static L rec(Ev*o,L*R,int v){
  int nf=o->nf;
  if(v==nf){ for(int e=0;e<o->ny;e++){ if(R[e]%o->den[e]) return 0; if(R[e]<o->need[e]*o->den[e]) return 0; } return 1; }
  // bounds on k_v from constraints where later vars have nonneg... use only constraints with zero coeffs on later vars plus pairwise FM is complex: do simple bound: lo=nk, hi from any constraint with cf[v]>0 and cf[later]>=0
  L lo=o->nk[v], hi=(L)4e18;
  { // Fourier-Motzkin: rows r - sum_{u>=v} a_u k_u >= 0
    static L RR[2][400], AA[2][400][3]; int m=0, cur=0;
    for(int e=0;e<o->ny;e++){ RR[0][m]=R[e]-o->need[e]*o->den[e]; for(int u=0;u<3;u++) AA[0][m][u]=(u<nf)?o->cf[e][u]:0; m++; }
    for(int u=v;u<nf;u++){ RR[0][m]=-o->nk[u]; for(int q=0;q<3;q++) AA[0][m][q]=(q==u)?-1:0; m++; }
    for(int el=nf-1;el>v;el--){ int nm=0; int nx=1-cur;
      for(int i2=0;i2<m;i2++) if(AA[cur][i2][el]==0 && nm<400){ RR[nx][nm]=RR[cur][i2]; for(int q=0;q<3;q++) AA[nx][nm][q]=AA[cur][i2][q]; nm++; }
      for(int i2=0;i2<m;i2++) if(AA[cur][i2][el]>0) for(int j2=0;j2<m;j2++) if(AA[cur][j2][el]<0 && nm<400){
        L p=-AA[cur][j2][el], q2=AA[cur][i2][el];
        RR[nx][nm]=p*RR[cur][i2]+q2*RR[cur][j2]; for(int q=0;q<3;q++) AA[nx][nm][q]=p*AA[cur][i2][q]+q2*AA[cur][j2][q]; nm++; }
      m=nm; cur=nx; }
    for(int i2=0;i2<m;i2++){ L a=AA[cur][i2][v], r=RR[cur][i2]; int other=0; for(int q=0;q<3;q++) if(q!=v && q>=v && q<nf && AA[cur][i2][q]) other=1; if(other) continue;
      if(a>0){ L h=fl(r,a); if(h<hi) hi=h; } else if(a<0){ L l=ce(r,a); if(l>lo) lo=l; } else if(r<0) return 0; }
  }
  if(hi>(L)2000000){ fprintf(stderr,"unbounded var g%d\n",o->g); exit(1); }
  L n=0; L R2[10];
  if(v==nf-1){
    // innermost: arithmetic
    L lo2=lo, hi2=hi;
    for(int e=0;e<o->ny;e++){ L a=o->cf[e][v], r=R[e]-o->need[e]*o->den[e];
      if(a>0){ L h=fl(r,a); if(h<hi2) hi2=h; } else if(a<0){ L l=ce(r,a); if(l>lo2) lo2=l; } else if(r<0) return 0; }
    if(hi2<lo2) return 0;
    int alld=1; for(int e=0;e<o->ny;e++) if(o->den[e]!=1){alld=0;break;}
    if(alld) return hi2-lo2+1;
    L P=1; for(int e=0;e<o->ny;e++){ L d=o->den[e]; L a=P,b=d; while(b){L t=a%b;a=b;b=t;} P=P/a*d; }
    for(L k=lo2;k<lo2+P&&k<=hi2;k++){ int ok=1; for(int e=0;e<o->ny;e++) if((R[e]-o->cf[e][v]*k)%o->den[e]){ok=0;break;} if(ok) n+=(hi2-k)/P+1; }
    return n;
  }
  for(L k=lo;k<=hi;k++){ for(int e=0;e<o->ny;e++) R2[e]=R[e]-o->cf[e][v]*k; n+=rec(o,R2,v+1); }
  return n;
}
static L cnt(Ev*o,L*x){
  for(int i=0;i<o->nc;i++){ L v=o->cons[i][NX]; for(int j=0;j<NX;j++) v+=o->cons[i][j]*x[j]; if(v) return 0; }
  L R[10]; for(int e=0;e<o->ny;e++){ L v=o->f[e][NX]; for(int j=0;j<NX;j++) v+=o->f[e][j]*x[j]; R[e]=v; }
  return rec(o,R,0);
}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); NX=atoi(argv[2]); fscanf(f,"%d",&NE); E=calloc(NE,sizeof(Ev));
  for(int i=0;i<NE;i++){ Ev*o=&E[i]; fscanf(f,"%d %d %lld %d",&o->g,&o->start,&o->w,&o->nf); for(int j=0;j<o->nf;j++) fscanf(f,"%d",&o->nk[j]);
    fscanf(f,"%d",&o->nc); for(int c=0;c<o->nc;c++) for(int j=0;j<=NX;j++) fscanf(f,"%lld",&o->cons[c][j]);
    fscanf(f,"%d",&o->ny); for(int e=0;e<o->ny;e++){ fscanf(f,"%lld %lld",&o->den[e],&o->need[e]); for(int j=0;j<=NX;j++) fscanf(f,"%lld",&o->f[e][j]); for(int j=0;j<o->nf;j++) fscanf(f,"%lld",&o->cf[e][j]); } }
  L p[MX];
  while(1){ for(int j=0;j<NX;j++) if(scanf("%lld",&p[j])!=1) return 0;
    L tot=0, st=0, en=0; static L PG[20000]; static int seen_[20000]; int ng=0; static int lst[20000];
    for(int i=0;i<NE;i++){ Ev*o=&E[i]; L x[MX]; for(int j=0;j<NX;j++) x[j]=p[j]; if(o->start){x[0]++;x[1]++;}
      L c=cnt(o,x); if(c){ if(o->start) st+=o->w*c; else en+=o->w*c; if(!seen_[o->g]){seen_[o->g]=1;lst[ng++]=o->g;PG[o->g]=0;} PG[o->g]+=(o->start?1:-1)*o->w*c; } }
    for(int j=0;j<NX;j++) printf("%lld ",p[j]); printf(": %lld S %lld E %lld |",st-en,st,en); for(int q=0;q<ng;q++){ if(PG[lst[q]]) printf(" %d:%lld",lst[q],PG[lst[q]]); seen_[lst[q]]=0;} printf("\n"); fflush(stdout); }
}
