// fast per-structure Delta evaluator. usage: fev ev.txt < points (s t c1 c2 c3 per line) ; prints "s t c1 c2 c3 : g:val ..."
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long L;
typedef struct{ int g,start; L w; int nf; int nk[2]; int nc; L cons[4][6]; int ny; L den[8],need[8],f[8][6],cf[8][2]; } Ev;
Ev E[7000]; int NE;
static L fl(L a,L b){ L q=a/b; if((a%b!=0)&&((a<0)!=(b<0))) q--; return q; }
static L ce(L a,L b){ return -fl(-a,b); }
static L cnt(Ev*o,L*x){
  for(int i=0;i<o->nc;i++){ L v=o->cons[i][5]; for(int j=0;j<5;j++) v+=o->cons[i][j]*x[j]; if(v) return 0; }
  L base[8]; for(int e=0;e<o->ny;e++){ L v=o->f[e][5]; for(int j=0;j<5;j++) v+=o->f[e][j]*x[j]; base[e]=v; }
  // val_e = (base - cf0 k0 - cf1 k1)/den >= need, integral
  if(o->nf==0){ for(int e=0;e<o->ny;e++){ if(base[e]%o->den[e]) return 0; if(base[e]/o->den[e]<o->need[e]) return 0;} return 1; }
  if(o->nf==1){ L lo=o->nk[0], hi=(L)4e18; for(int e=0;e<o->ny;e++){ L a=o->cf[e][0], r=base[e]-o->need[e]*o->den[e];
      if(a>0){ L h=fl(r,a); if(h<hi) hi=h; } else if(a<0){ L l=ce(r,a); if(l>lo) lo=l; } else if(r<0) return 0; }
    if(hi>(L)1e17){ fprintf(stderr,"unbounded\n"); exit(1);} L n=0; if(hi<lo) return 0; L P=1; for(int e=0;e<o->ny;e++){ L d=o->den[e]; L a=P,b=d; while(b){L t=a%b;a=b;b=t;} P=P/a*d; }
    for(L k=lo;k<lo+P && k<=hi;k++){ int ok=1; for(int e=0;e<o->ny;e++) if((base[e]-o->cf[e][0]*k)%o->den[e]){ok=0;break;} if(ok) n+=(hi-k)/P+1; } return n; }
  // 2 free: loop k1, inner range k0
  L lo1=o->nk[1], hi1=(L)4e18;
  // bound k1 from constraints with cf0==0
  for(int e=0;e<o->ny;e++) if(o->cf[e][0]==0){ L a=o->cf[e][1], r=base[e]-o->need[e]*o->den[e]; if(a>0){L h=fl(r,a); if(h<hi1)hi1=h;} else if(a<0){L l=ce(r,a); if(l>lo1)lo1=l;} else if(r<0) return 0; }
  { L R[8],A0[8],A1[8]; int m=0; for(int e=0;e<o->ny;e++){ R[m]=base[e]-o->need[e]*o->den[e]; A0[m]=o->cf[e][0]; A1[m]=o->cf[e][1]; m++; }
    R[m]=-o->nk[0]; A0[m]=-1; A1[m]=0; m++;   // k0>=nk0  : -nk0 + k0 >=0  i.e. r - a0 k0 with a0=-1
    for(int i=0;i<m;i++) if(A0[i]>0) for(int j=0;j<m;j++) if(A0[j]<0){
      L rr=(-A0[j])*R[i]+A0[i]*R[j], cc=(-A0[j])*A1[i]+A0[i]*A1[j];
      if(cc>0){ L h=fl(rr,cc); if(h<hi1) hi1=h; } else if(cc<0){ L l=ce(rr,cc); if(l>lo1) lo1=l; } else if(rr<0) return 0; }
  }
  if(hi1>(L)1e7){ fprintf(stderr,"unb k1\n"); exit(1);}
  L n=0;
  for(L k1=lo1;k1<=hi1;k1++){
    L lo=o->nk[0], hi=(L)4e18; int any=0;
    for(int e=0;e<o->ny;e++){ L a=o->cf[e][0], r=base[e]-o->cf[e][1]*k1-o->need[e]*o->den[e];
      if(a>0){ L h=fl(r,a); if(h<hi) hi=h; } else if(a<0){ L l=ce(r,a); if(l>lo) lo=l; } else if(r<0){ any=1; break; } }
    if(any) continue; if(hi>(L)1e17){fprintf(stderr,"unb2\n"); exit(1);}
    if(hi<lo) continue;
    int alld=1; for(int e=0;e<o->ny;e++) if(o->den[e]!=1){alld=0;break;}
    if(alld){ n+=hi-lo+1; continue; }
    L P=1; for(int e=0;e<o->ny;e++){ L d=o->den[e]; L a=P,b=d; while(b){L t=a%b;a=b;b=t;} P=P/a*d; }
    for(L k=lo;k<lo+P && k<=hi;k++){ int ok=1; for(int e=0;e<o->ny;e++) if((base[e]-o->cf[e][0]*k-o->cf[e][1]*k1)%o->den[e]){ok=0;break;} if(ok) n+=(hi-k)/P+1; }
  }
  return n;
}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); fscanf(f,"%d",&NE);
  for(int i=0;i<NE;i++){ Ev*o=&E[i]; fscanf(f,"%d %d %lld %d",&o->g,&o->start,&o->w,&o->nf); for(int j=0;j<o->nf;j++) fscanf(f,"%d",&o->nk[j]);
    fscanf(f,"%d",&o->nc); for(int c=0;c<o->nc;c++) for(int j=0;j<6;j++) fscanf(f,"%lld",&o->cons[c][j]);
    fscanf(f,"%d",&o->ny); for(int e=0;e<o->ny;e++){ fscanf(f,"%lld %lld",&o->den[e],&o->need[e]); for(int j=0;j<6;j++) fscanf(f,"%lld",&o->f[e][j]); for(int j=0;j<o->nf;j++) fscanf(f,"%lld",&o->cf[e][j]); } }
  static L acc[800]; L p[5];
  while(scanf("%lld %lld %lld %lld %lld",&p[0],&p[1],&p[2],&p[3],&p[4])==5){
    memset(acc,0,sizeof acc);
    for(int i=0;i<NE;i++){ Ev*o=&E[i]; L x[5]; for(int j=0;j<5;j++) x[j]=p[j]; if(o->start){x[0]++;x[1]++;}
      L c=cnt(o,x); if(c) acc[o->g]+= (o->start?1:-1)*o->w*c; }
    printf("%lld %lld %lld %lld %lld :",p[0],p[1],p[2],p[3],p[4]); for(int g=0;g<800;g++) if(acc[g]) printf(" %d:%lld",g,acc[g]); printf("\n"); }
}
