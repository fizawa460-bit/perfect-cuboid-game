#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64; typedef __uint128_t u128;
static const u64 P=2305843009213693951ULL;
static inline u64 mm(u64 a,u64 b){u128 r=(u128)a*b; u64 lo=(u64)(r&P), hi=(u64)(r>>61); u64 s=lo+hi; if(s>=P)s-=P; return s;}
static inline u64 ad(u64 a,u64 b){u64 s=a+b; if(s>=P)s-=P; return s;}
typedef struct {int s,len; int p[64]; u64 f,fc,X0,X2;} Ent; /* fc = f*c/C(s,2) mod P (chi at transposition) */
Ent *E[200]; int nE[200];
u64 C[130][130];
int main(int argc,char**argv){
  for(int i=0;i<130;i++){C[i][0]=1;for(int j=1;j<=i;j++)C[i][j]=ad(C[i-1][j-1],j<=i-1?C[i-1][j]:0);}
  int n,g,T; scanf("%d %d %d",&n,&g,&T); int cl[64][3][3];
  for(int t=0;t<T;t++)for(int i=0;i<3;i++)for(int j=0;j<3;j++)scanf("%d",&cl[t][i][j]);
  int w=(n-g)/2;
  FILE*fe=fopen(argv[1],"r"); int s;
  while(fscanf(fe,"%d",&s)==1){ if(s>w) break;int cnt; fscanf(fe,"%d",&cnt); E[s]=malloc(sizeof(Ent)*(cnt?cnt:1)); nE[s]=cnt;
    for(int k=0;k<cnt;k++){Ent*e=&E[s][k]; e->s=s; fscanf(fe,"%d",&e->len); for(int t=0;t<e->len;t++)fscanf(fe,"%d",&e->p[t]);
      fscanf(fe,"%llu %llu %llu %llu",&e->f,&e->fc,&e->X0,&e->X2);}}
  fclose(fe);
  u64 S[64]; memset(S,0,sizeof S);
  for(int s0=0;s0<=w;s0+=2){int s1=w-s0; if(s1%2) continue;
   for(int i0=0;i0<nE[s0];i0++){Ent*a=&E[s0][i0];
    for(int i1=0;i1<nE[s1];i1++){Ent*b=&E[s1][i1];
      u64 prod[64]; int sg[64]; int any=0;
      for(int t=0;t<T;t++){u64 pr=1; int ok=1;
        for(int c=0;c<3&&ok;c++){int n4=cl[t][c][0],n2=cl[t][c][1]; u64 v=0;
          for(int a1=0;a1<=n4;a1++){int b1=s0-2*a1; if(b1<0||b1>n2)continue; int a2=n4-a1,b2=n2-b1; if(2*a2+b2!=s1)continue;
            u64 x,y;
            /* chi of entry at (2^al,1^be) */
            #define CH(e,al,be,out) { if((al)==0) out=e->f; else if((al)==1 && (be)==e->s-2) out=e->fc; else if((be)==0) out=e->X0; else if((be)==2) out=e->X2; else {fprintf(stderr,"bad %d %d %d\n",e->s,al,be); exit(1);} }
            CH(a,a1,b1,x); CH(b,a2,b2,y);
            v=ad(v,mm(mm(C[n4][a1],C[n2][b1]),mm(x,y)));}
          if(v==0) ok=0; else pr=mm(pr,v);}
        prod[t]=ok?pr:0; if(ok&&pr)any=1;}
      if(!any)continue;
      /* build lambda beta set */
      int L=2*(a->len>b->len?a->len:b->len)+4; int c0,c1;
      if(g){c0=L/2+1;c1=L/2-1;} else {c0=c1=L/2;}
      static int beads[300]; static char occ[700]; int nb=0;
      for(int k=0;k<c0;k++){int pk=k<a->len?a->p[k]:0; beads[nb++]=2*(pk+(c0-1-k));}
      for(int k=0;k<c1;k++){int pk=k<b->len?b->p[k]:0; beads[nb++]=2*(pk+(c1-1-k))+1;}
      int mx=0; for(int k=0;k<nb;k++) if(beads[k]>mx)mx=beads[k];
      memset(occ,0,mx+1); for(int k=0;k<nb;k++)occ[beads[k]]=1;
      /* lambda parts */
      static int lam[300]; int ll=0,idx=0;
      for(int pos=mx;pos>=0;pos--) if(occ[pos]){int v=pos-(nb-1-idx); idx++; if(v>0)lam[ll++]=v;}
      /* hook product */
      static int conj[300]; int lc=ll?lam[0]:0; for(int j=0;j<lc;j++){int c=0; for(int i=0;i<ll;i++) if(lam[i]>j)c++; conj[j]=c;}
      u64 H=1; for(int i=0;i<ll;i++)for(int j=0;j<lam[i];j++) H=mm(H,(u64)(lam[i]-j+conj[j]-i-1));
      /* 2-sign: slide beads */
      int sgn=1;
      for(int pos=0;pos<=mx;pos++) if(occ[pos]){int b0=pos; while(b0>=2 && !occ[b0-2]){ if(occ[b0-1]) sgn=-sgn; occ[b0]=0; b0-=2; occ[b0]=1;} }
      for(int t=0;t<T;t++) if(prod[t]){u64 v=mm(prod[t],H); S[t]= sgn>0? ad(S[t],v) : ad(S[t],P-v);}
    }}}
  for(int t=0;t<T;t++) printf("%llu\n",S[t]);
  return 0;}
