/* Independent audit counter (AUDIT-3). Counts F_l-rational legs f = x N^2/D^2
   (N,D monic deg m=(p-1)/2) by type label (k1,k-1,ki,k-i).
   mode brute: enumerate N,D.  mode odd K: enumerate H (deg p-2K) and A (deg K)
   with yN(y^2)-D(y^2) = H A^2, a_{K-1} = -(1+h_{d-1})/2.
   usage: ol p l brute [s n] | ol p l odd K [s n] */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int L, P, M, inv[1000], ival;
typedef struct { int d; int c[40]; } poly;
static void trim(poly *a){ while(a->d>=0 && a->c[a->d]==0) a->d--; }
static void pmod(poly *a, const poly *b){ /* a = a mod b, b monic not required */
  int ib = inv[b->c[b->d]];
  while(a->d >= b->d){
    int q = (long)a->c[a->d]*ib % L; int s=a->d-b->d;
    for(int j=0;j<=b->d;j++){ a->c[s+j] = (a->c[s+j] - (long)q*b->c[j]) % L; if(a->c[s+j]<0) a->c[s+j]+=L; }
    trim(a);
  }
}
static void pgcd(poly *r, const poly *a0, const poly *b0){
  poly a=*a0, b=*b0, t;
  while(b.d>=0){ pmod(&a,&b); t=a; a=b; b=t; }
  *r=a;
}
static void deriv(poly *r, const poly *a){ r->d=a->d-1; for(int j=1;j<=a->d;j++) r->c[j-1]=(long)j*a->c[j]%L; trim(r); }
static void mul(poly *r, const poly *a, const poly *b){
  poly t; t.d=a->d+b->d; for(int j=0;j<=t.d;j++) t.c[j]=0;
  for(int i=0;i<=a->d;i++) if(a->c[i]) for(int j=0;j<=b->d;j++) t.c[i+j]=(t.c[i+j]+(long)a->c[i]*b->c[j])%L;
  trim(&t); *r=t;
}
static int sqfree(const poly *a){ poly d,g; deriv(&d,a); pgcd(&g,a,&d); return g.d==0; }
/* returns number of double roots, or -1 if a root of mult>=3 */
static int typek(const poly *a){
  poly d,g,dd,h; deriv(&d,a); pgcd(&g,a,&d); if(g.d==0) return 0;
  deriv(&dd,&d); pgcd(&h,&g,&dd); if(h.d>0) return -1; return g.d;
}
static long long cnt[16][16][16][16];
static void check(const poly *N, const poly *D){
  if(N->c[0]==0 || D->c[0]==0) return;
  poly g; pgcd(&g,N,D); if(g.d>0) return;
  if(!sqfree(N)||!sqfree(D)) return;
  poly N2,D2,xN2; mul(&N2,N,N); mul(&D2,D,D);
  xN2.d=N2.d+1; xN2.c[0]=0; for(int j=0;j<=N2.d;j++) xN2.c[j+1]=N2.c[j];
  int cs[4]={1,L-1,ival,L-ival}, k[4], tot=0;
  for(int t=0;t<4;t++){
    poly Pc=xN2; for(int j=0;j<=D2.d;j++){ Pc.c[j]=(Pc.c[j]-(long)cs[t]*D2.c[j])%L; if(Pc.c[j]<0)Pc.c[j]+=L; }
    trim(&Pc); k[t]=typek(&Pc); if(k[t]<0) return; tot+=k[t];
  }
  if(tot!=P-1) return;
  cnt[k[0]][k[1]][k[2]][k[3]]++;
}
int main(int argc,char**argv){
  P=atoi(argv[1]); L=atoi(argv[2]); M=(P-1)/2;
  inv[1]=1; for(int a=2;a<L;a++) for(int b=1;b<L;b++) if(a*b%L==1){inv[a]=b;break;}
  ival=-1; for(int a=2;a<L;a++) if(a*a%L==L-1){ival=a;break;}
  if(ival<0){fprintf(stderr,"l not 1 mod 4\n");return 1;}
  int brute = !strcmp(argv[3],"brute");
  int K = brute?0:atoi(argv[4]);
  int ai = brute?4:5; long long s=0,n=1; if(argc>ai+1){ s=atoll(argv[ai]); n=atoll(argv[ai+1]); }
  if(brute){
    long long tot=1; for(int j=0;j<2*M;j++) tot*=L;
    poly N,D; N.d=D.d=M; N.c[M]=D.c[M]=1;
    for(long long idx=s; idx<tot; idx+=n){
      long long x=idx; for(int j=0;j<M;j++){N.c[j]=x%L;x/=L;} for(int j=0;j<M;j++){D.c[j]=x%L;x/=L;}
      check(&N,&D);
    }
  } else {
    int dH=P-2*K; long long tot=1; for(int j=0;j<dH+K-1;j++) tot*=L;
    poly H,A,F,A2; H.d=dH; H.c[dH]=1; A.d=K; A.c[K]=1;
    int inv2=inv[2];
    for(long long idx=s; idx<tot; idx+=n){
      long long x=idx; for(int j=0;j<(K>=1?dH:dH-1);j++){H.c[j]=x%L;x/=L;} for(int j=0;j<K-1;j++){A.c[j]=x%L;x/=L;}
      if(K>=1){ int hd1 = dH>=1 ? H.c[dH-1] : 0; /* if dH==0, H=1, coefficient h_{-1}=0 */
        A.c[K-1] = (long)(L - (1+hd1)%L)%L * inv2 % L; }
      else { H.c[dH-1]=L-1; }
      mul(&A2,&A,&A); mul(&F,&H,&A2);
      if(F.d!=P) continue;
      poly N,D; N.d=M; D.d=M;
      for(int j=0;j<=M;j++){ N.c[j]=F.c[2*j+1]; D.c[j]=(L-F.c[2*j])%L; }
      if(D.c[M]!=1||N.c[M]!=1){ fprintf(stderr,"monic fail\n"); return 2; }
      check(&N,&D);
    }
  }
  for(int a=0;a<16;a++)for(int b=0;b<16;b++)for(int c=0;c<16;c++)for(int d=0;d<16;d++)
    if(cnt[a][b][c][d]) printf("%d%d%d%d %lld\n",a,b,c,d,cnt[a][b][c][d]);
  return 0;
}
