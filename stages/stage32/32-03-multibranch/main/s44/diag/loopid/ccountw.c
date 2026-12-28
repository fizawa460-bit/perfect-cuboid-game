// direct count C(s,t | c) for all structures in a sk file, s,t <= SM. usage: ccount skfile K SM c1..cK  -> prints "s t C" for all s,t
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXE 24
#define MS 128
typedef long long ll; typedef __int128 i128;
int K,SM,cc[8]; int Q=-1; int degf[16];
int ne, eu[MAXE], ev[MAXE]; // faces: 0=a,1=b,2..=others
int last[16]; int rem[16];
static ll H[8][8][8][MS][MS]; // [naa][nab][nbb][sp][tp] weighted histogram  (use ll, may overflow? weights*counts)
int zord[MAXE], nz, naa,nab,nbb; ll wt;
int rc[16]; // remaining incidences per face
void rec(int k,int sp,int tp){
  if(sp>SM||tp>SM) return;
  if(k==nz){ H[naa][nab][nbb][sp][tp]+=wt; return; }
  int e=zord[k], u=eu[e], v=ev[e];
  int lo=1, hi=1000;
  if(u>=2&&v>=2&&u==v){ int r=rem[u]-(rc[u]-2); hi=r/2; if(rc[u]==2){ if(rem[u]%2) return; lo=hi=rem[u]/2; } }
  else{
    if(u>=2){ int r=rem[u]-(rc[u]-1); if(r<hi)hi=r; if(rc[u]==1){ lo=rem[u]; if(hi>lo)hi=lo; } }
    if(v>=2){ int r=rem[v]-(rc[v]-1); if(r<hi)hi=r; if(rc[v]==1){ if(rem[v]>lo) lo=rem[v]; if(hi>rem[v]) hi=rem[v]; } }
    if(u==0||v==0||u==1||v==1){ int room = (u==0||v==0)? SM-sp : SM-tp; if(room<hi) hi=room; }
  }
  if(u>=2) rc[u]--; if(v>=2) rc[v]--;
  for(int L=lo;L<=hi;L++){
    int nsp=sp,ntp=tp;
    if(u==0) nsp+=L; if(v==0) nsp+=L; if(u==1) ntp+=L; if(v==1) ntp+=L;
    if(u>=2) rem[u]-=L; if(v>=2) rem[v]-=L;
    rec(k+1,nsp,ntp);
    if(u>=2) rem[u]+=L; if(v>=2) rem[v]+=L;
  }
  if(u>=2) rc[u]++; if(v>=2) rc[v]++;
}
int fidx(char c){ return c=='a'?0: c=='b'?1: 2+(c-'0'); }
int main(int argc,char**argv){
  K=atoi(argv[2]); SM=atoi(argv[3]); for(int i=0;i<K;i++) cc[i]=atoi(argv[4+i]); if(argc>4+K) Q=atoi(argv[4+K]);
  FILE*f=fopen(argv[1],"r"); char line[4096];
  memset(H,0,sizeof H);
  while(fgets(line,sizeof line,f)){
    char*p=strtok(line," \n"); ll wt0=atoll(p); wt=wt0; ne=0;
    while((p=strtok(NULL," \n"))){ eu[ne]=fidx(p[0]); ev[ne]=fidx(p[1]); ne++; }
    for(int ff=0;ff<16;ff++)degf[ff]=0; for(int e=0;e<ne;e++){degf[eu[e]]++; degf[ev[e]]++;}
    naa=nab=nbb=0; nz=0;
    for(int e=0;e<ne;e++){ int u=eu[e],v=ev[e];
      if(u<2&&v<2){ if(u==0&&v==0)naa++; else if(u==1&&v==1)nbb++; else nab++; }
      else zord[nz++]=e; }
    // order z-edges: by smallest-budget face first (simple: as is), compute last index per face
    for(int ff=0;ff<16;ff++){last[ff]=-1;}
    for(int k=0;k<nz;k++){int e=zord[k]; if(eu[e]>=2) last[eu[e]]=k; if(ev[e]>=2) last[ev[e]]=k;}
    int pm[8]; for(int i=0;i<K;i++) pm[i]=i;
    while(1){
      int okf=1; for(int ff=2;ff<2+K;ff++){ rem[ff]=cc[pm[ff-2]]; rc[ff]=0; if(last[ff]<0 && rem[ff]!=0) okf=0; }
      for(int k=0;k<nz;k++){int e=zord[k]; if(eu[e]>=2) rc[eu[e]]++; if(ev[e]>=2) rc[ev[e]]++;}
      if(Q>=0){ int fq=-1; for(int ff=2;ff<2+K;ff++) if(pm[ff-2]==Q) fq=ff; wt=wt0*degf[fq]; }
      if(okf && wt) rec(0,0,0);
      // next permutation
      int i=K-2; while(i>=0 && pm[i]>=pm[i+1]) i--; if(i<0) break;
      int j=K-1; while(pm[j]<=pm[i]) j--; int tmp=pm[i]; pm[i]=pm[j]; pm[j]=tmp;
      for(int l=i+1,r=K-1;l<r;l++,r--){tmp=pm[l];pm[l]=pm[r];pm[r]=tmp;}
    }
  }
  // F[n1][n2][n3][s][t]: number of ways with aa (2 each), ab (1,1), bb(0,2), all lengths>=1
  static i128 C[MS][MS]; memset(C,0,sizeof C);
  static ll G[MS][MS];
  for(int a=0;a<8;a++)for(int b=0;b<8;b++)for(int d=0;d<8;d++){
    int any=0; for(int s=0;s<=SM&&!any;s++)for(int t=0;t<=SM;t++) if(H[a][b][d][s][t]){any=1;break;}
    if(!any) continue;
    // G(s,t) = #solutions: s = 2*Saa + Sab, t = Sab + 2*Sbb, Saa = sum of a parts>=1 etc.
    memset(G,0,sizeof G);
    // composition counts
    // comp(n,k) = C(n-1,k-1) for n>=k>=1; comp(0,0)=1
    for(int Sab=0;Sab<=SM;Sab++){
      ll cab = (b==0)? (Sab==0) : (Sab>=b ? 0 : 0);
      // compute binomial
      if(b>0 && Sab>=b){ ll r=1; for(int i=1;i<=b-1;i++){ r=r*(Sab-1-(b-1)+i)/i; } cab=r; }
      if(!cab) continue;
      for(int Saa=0;2*Saa+Sab<=SM;Saa++){
        ll caa=(a==0)?(Saa==0):0; if(a>0&&Saa>=a){ ll r=1; for(int i=1;i<=a-1;i++) r=r*(Saa-1-(a-1)+i)/i; caa=r; }
        if(!caa) continue;
        for(int Sbb=0;Sab+2*Sbb<=SM;Sbb++){
          ll cbb=(d==0)?(Sbb==0):0; if(d>0&&Sbb>=d){ ll r=1; for(int i=1;i<=d-1;i++) r=r*(Sbb-1-(d-1)+i)/i; cbb=r; }
          if(!cbb) continue;
          G[2*Saa+Sab][Sab+2*Sbb]+=cab*caa*cbb;
        }
      }
    }
    for(int s1=0;s1<=SM;s1++)for(int t1=0;t1<=SM;t1++){ ll h=H[a][b][d][s1][t1]; if(!h) continue;
      for(int s2=0;s1+s2<=SM;s2++)for(int t2=0;t1+t2<=SM;t2++) if(G[s2][t2]) C[s1+s2][t1+t2]+=(i128)h*G[s2][t2]; }
  }
  for(int s=0;s<=SM;s++)for(int t=0;t<=SM;t++){ i128 v=C[s][t]; char buf[64]; int n=0, neg=v<0; if(neg)v=-v; do{buf[n++]='0'+(int)(v%10); v/=10;}while(v); printf("%d %d %s",s,t,neg?"-":""); while(n) putchar(buf[--n]); putchar('\n'); }
}
