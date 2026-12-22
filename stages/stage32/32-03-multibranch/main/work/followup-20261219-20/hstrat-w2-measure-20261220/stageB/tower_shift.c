#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef int64_t i64;
typedef __int128 i128;
static i64 MOD;
static i64 mulmod(i64 a, i64 b){ return (i64)((i128)a*b % MOD); }
static i64 addmod(i64 a, i64 b){ i64 s=a+b; if(s>=MOD) s-=MOD; return s; }
static i64 submod(i64 a, i64 b){ i64 s=a-b; if(s<0) s+=MOD; return s; }
int main(int argc, char**argv){
    if(argc<9){ fprintf(stderr,"usage: in out ndeg m mp A a0re a0im\n"); return 1; }
    const char* fin=argv[1]; const char* fout=argv[2];
    int ndeg=atoi(argv[3]); int m=atoi(argv[4]); int mp=atoi(argv[5]);
    long A=atol(argv[6]); long a0re=atol(argv[7]); long a0im=atol(argv[8]);
    MOD=1; for(int i=0;i<18;i++) MOD*=7;
    long N=1; for(int i=0;i<m;i++) N*=7;
    long Np=1; for(int i=0;i<mp;i++) Np*=7;
    int nk=ndeg+1;
    i64* in=malloc((size_t)nk*N*2*sizeof(i64));
    i64* out=calloc((size_t)nk*Np*2,sizeof(i64));
    if(!in||!out){ fprintf(stderr,"alloc fail\n"); return 1; }
    FILE* f=fopen(fin,"rb"); if(!f){perror("in");return 1;}
    if(fread(in,sizeof(i64),(size_t)nk*N*2,f)!=(size_t)nk*N*2){fprintf(stderr,"short read\n");return 1;}
    fclose(f);
    // comb Pascal mod MOD
    static i64 comb[256][256];
    for(int i=0;i<nk;i++){ comb[i][0]=comb[i][i]=1%MOD; for(int k=1;k<i;k++) comb[i][k]=addmod(comb[i-1][k-1],comb[i-1][k]); }
    // a0 powers
    i64 pwre[256], pwim[256];
    pwre[0]=1; pwim[0]=0;
    i64 are=((a0re%MOD)+MOD)%MOD, aim=((a0im%MOD)+MOD)%MOD;
    for(int i=1;i<nk;i++){ pwre[i]=submod(mulmod(pwre[i-1],are),mulmod(pwim[i-1],aim)); pwim[i]=addmod(mulmod(pwre[i-1],aim),mulmod(pwim[i-1],are)); }
    // Q
    long min_q=0;
    for(int i=0;i<nk;i++) for(long r=0;r<N;r++){
        long base_r = (mp>m)?7*r:r;
        long E=base_r + A*i;
        long q = E>=0 ? E/Np : -((-E+Np-1)/Np);
        if(q<min_q) min_q=q;
    }
    long Q=-min_q;
    i64 pow7[64]; pow7[0]=1; for(int i=1;i<64;i++) pow7[i]=mulmod(pow7[i-1],7);
    for(int i=0;i<nk;i++){
        for(long r=0;r<N;r++){
            i64 sre=in[((size_t)i*N+r)*2], sim=in[((size_t)i*N+r)*2+1];
            if(sre==0 && sim==0) continue;
            long base_r=(mp>m)?7*r:r;
            long E=base_r + A*i;
            long R=((E%Np)+Np)%Np;
            long q=(E>=0?E/Np:-((-E+Np-1)/Np))+Q;
            if(q>=18) continue;
            i64 coef7 = q>=0?pow7[q]:0;
            if(coef7==0) continue;
            for(int k=0;k<=i;k++){
                i64 c=mulmod(comb[i][k],coef7);
                if(c==0) continue;
                int e=i-k;
                // t = S * a0^e
                i64 tre=submod(mulmod(sre,pwre[e]),mulmod(sim,pwim[e]));
                i64 tim=addmod(mulmod(sre,pwim[e]),mulmod(sim,pwre[e]));
                size_t idx=((size_t)k*Np+R)*2;
                out[idx]=addmod(out[idx],mulmod(c,tre));
                out[idx+1]=addmod(out[idx+1],mulmod(c,tim));
            }
        }
    }
    f=fopen(fout,"wb"); if(!f){perror("out");return 1;}
    fwrite(out,sizeof(i64),(size_t)nk*Np*2,f); fclose(f);
    fprintf(stderr,"shift m=%d->%d N=%ld Np=%ld Q=%ld done\n",m,mp,N,Np,Q);
    return 0;
}
