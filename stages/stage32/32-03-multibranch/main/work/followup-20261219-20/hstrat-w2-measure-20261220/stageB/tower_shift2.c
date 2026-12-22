#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef int64_t i64;
typedef __int128 i128;
static i64 MOD;
#define VINF 1000000000
typedef struct { int32_t v; int32_t pad; i64 re; i64 im; } Entry;
static i64 mulmod(i64 a, i64 b){ return (i64)((i128)a*b % MOD); }
static i64 addmod(i64 a, i64 b){ i64 s=a+b; if(s>=MOD) s-=MOD; return s; }
static i64 submod(i64 a, i64 b){ i64 s=a-b; if(s<0) s+=MOD; return s; }
static i64 invmod(i64 a){
    // a coprime to 7, MOD=7^18; Newton iteration
    i64 x=1; i64 a7=((a%7)+7)%7;
    for(int i=0;i<5;i++) x=(x*a7)%7;
    for(int i=0;i<6;i++){ x=mulmod(x, submod(2, mulmod(a,x))); }
    return x;
}
static int vp_small(long n){ if(n==0) return VINF; int v=0; while(n%7==0){n/=7;v++;} return v; }
static void normalize(Entry* e){
    if(e->re==0 && e->im==0){ e->v=VINF; return; }
    while(e->re%7==0 && e->im%7==0){ e->re/=7; e->im/=7; e->v++; }
}
static void add_term(Entry* out, int tv, i64 tre, i64 tim){
    if(tre==0 && tim==0) return;
    // normalize term
    while(tre%7==0 && tim%7==0){ tre/=7; tim/=7; tv++; }
    if(out->v==VINF){ out->v=tv; out->re=tre; out->im=tim; return; }
    if(tv < out->v - 18){ out->v=tv; out->re=tre; out->im=tim; return; }
    if(tv > out->v + 18) return;
    if(tv < out->v){
        int sh=out->v-tv;
        i64 p=1; for(int i=0;i<sh;i++) p*=7;
        out->re=addmod(tre, mulmod(out->re,p));
        out->im=addmod(tim, mulmod(out->im,p));
        out->v=tv;
    } else {
        int sh=tv-out->v;
        i64 p=1; for(int i=0;i<sh;i++) p*=7;
        out->re=addmod(out->re, mulmod(tre,p));
        out->im=addmod(out->im, mulmod(tim,p));
    }
    normalize(out);
}
int main(int argc, char**argv){
    if(argc<9){ fprintf(stderr,"usage: in out ndeg m mp A a0re a0im\n"); return 1; }
    const char* fin=argv[1]; const char* fout=argv[2];
    int ndeg=atoi(argv[3]); int m=atoi(argv[4]); int mp=atoi(argv[5]);
    long A=atol(argv[6]); long a0re=atol(argv[7]); long a0im=atol(argv[8]);
    MOD=1; for(int i=0;i<18;i++) MOD*=7;
    long N=1; for(int i=0;i<m;i++) N*=7;
    long Np=1; for(int i=0;i<mp;i++) Np*=7;
    int nk=ndeg+1;
    Entry* in=malloc((size_t)nk*N*sizeof(Entry));
    Entry* out=malloc((size_t)nk*Np*sizeof(Entry));
    if(!in||!out){ fprintf(stderr,"alloc fail\n"); return 1; }
    for(size_t i=0;i<(size_t)nk*Np;i++){ out[i].v=VINF; out[i].pad=0; out[i].re=0; out[i].im=0; }
    FILE* f=fopen(fin,"rb"); if(!f){perror("in");return 1;}
    if(fread(in,sizeof(Entry),(size_t)nk*N,f)!=(size_t)nk*N){fprintf(stderr,"short read\n");return 1;}
    fclose(f);
    // factorial valuation/unit
    int fv[256]; i64 fu[256];
    fv[0]=0; fu[0]=1;
    for(int i=1;i<nk;i++){ int v=vp_small(i); long u=i; while(u%7==0)u/=7; fv[i]=fv[i-1]+v; fu[i]=mulmod(fu[i-1],u%MOD); }
    // comb val/unit
    static int combv[256][256]; static i64 combu[256][256];
    for(int i=0;i<nk;i++) for(int k=0;k<=i;k++){
        combv[i][k]=fv[i]-fv[k]-fv[i-k];
        combu[i][k]=mulmod(fu[i], invmod(mulmod(fu[k],fu[i-k])));
    }
    // a0 powers val/unit
    int pwv[256]; i64 pwre[256], pwim[256];
    pwv[0]=0; pwre[0]=1; pwim[0]=0;
    if(a0re==0 && a0im==0){
        for(int i=1;i<nk;i++){ pwv[i]=VINF; pwre[i]=0; pwim[i]=0; }
    } else {
        int v0=vp_small(a0re); int v1=vp_small(a0im); int va=v0<v1?v0:v1;
        long p=1; for(int i=0;i<va;i++)p*=7;
        i64 are=((a0re/p)%MOD+MOD)%MOD, aim=((a0im/p)%MOD+MOD)%MOD;
        for(int i=1;i<nk;i++){
            pwv[i]=pwv[i-1]+va;
            pwre[i]=submod(mulmod(pwre[i-1],are),mulmod(pwim[i-1],aim));
            pwim[i]=addmod(mulmod(pwre[i-1],aim),mulmod(pwim[i-1],are));
        }
    }
    long min_q=0;
    for(int i=0;i<nk;i++) for(long r=0;r<N;r++){
        long base_r=(mp>m)?7*r:r;
        long E=base_r+A*i;
        long q=E>=0?E/Np:-((-E+Np-1)/Np);
        if(q<min_q)min_q=q;
    }
    long Q=-min_q;
    for(int i=0;i<nk;i++){
        for(long r=0;r<N;r++){
            Entry s=in[(size_t)i*N+r];
            if(s.v==VINF) continue;
            long base_r=(mp>m)?7*r:r;
            long E=base_r+A*i;
            long R=((E%Np)+Np)%Np;
            long q=(E>=0?E/Np:-((-E+Np-1)/Np))+Q;
            for(int k=0;k<=i;k++){
                int e=i-k;
                if(pwv[e]==VINF) continue;
                int tv=s.v+combv[i][k]+pwv[e]+(int)q;
                i64 c=combu[i][k];
                i64 tre=submod(mulmod(s.re,pwre[e]),mulmod(s.im,pwim[e]));
                i64 tim=addmod(mulmod(s.re,pwim[e]),mulmod(s.im,pwre[e]));
                tre=mulmod(c,tre); tim=mulmod(c,tim);
                add_term(&out[(size_t)k*Np+R],tv,tre,tim);
            }
        }
    }
    f=fopen(fout,"wb"); if(!f){perror("out");return 1;}
    fwrite(out,sizeof(Entry),(size_t)nk*Np,f); fclose(f);
    fprintf(stderr,"shift2 m=%d->%d N=%ld Np=%ld Q=%ld done\n",m,mp,N,Np,Q);
    return 0;
}
