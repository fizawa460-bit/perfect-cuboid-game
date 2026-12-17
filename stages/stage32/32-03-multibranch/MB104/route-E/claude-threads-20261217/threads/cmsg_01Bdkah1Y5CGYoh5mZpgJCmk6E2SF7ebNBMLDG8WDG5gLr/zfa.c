// Nielsen classes of a layer (degree n, 6 involution types), BFS under pure braids,
// then family elements X1, R2, RX1R-, S (d half-turn) and random words: fixed counts.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXN 23
int n; int types[6];
typedef struct { uint8_t g[6][MAXN]; } T;
static void mulp(const uint8_t*a,const uint8_t*b,uint8_t*r){for(int i=0;i<n;i++)r[i]=b[a[i]];}
static void invp(const uint8_t*a,uint8_t*r){for(int i=0;i<n;i++)r[a[i]]=i;}
static void bmove(T*t,int j,int s){uint8_t a[MAXN],b[MAXN],x[MAXN],y[MAXN];memcpy(a,t->g[j],n);memcpy(b,t->g[j+1],n);
 if(s>0){invp(b,x);mulp(x,a,y);mulp(y,b,x);memcpy(t->g[j],b,n);memcpy(t->g[j+1],x,n);}
 else{mulp(a,b,x);invp(a,y);mulp(x,y,b);memcpy(t->g[j],b,n);memcpy(t->g[j+1],a,n);} }
typedef struct{int len;int j[64];int s[64];} W;
static void wapp(T*t,const W*w){for(int i=0;i<w->len;i++)bmove(t,w->j[i],w->s[i]);}
static void wcat(W*w,const W*u){for(int i=0;i<u->len;i++){w->j[w->len]=u->j[i];w->s[w->len]=u->s[i];w->len++;}}
static void wpush(W*w,int j,int s){w->j[w->len]=j;w->s[w->len]=s;w->len++;}
static W Aw(int j,int k){W w;w.len=0;for(int i=k-1;i>j;i--)wpush(&w,i,1);wpush(&w,j,1);wpush(&w,j,1);for(int i=j+1;i<k;i++)wpush(&w,i,-1);return w;}
static W winv(const W*w){W r;r.len=0;for(int i=w->len-1;i>=0;i--)wpush(&r,w->j[i],-w->s[i]);return r;}
static void canon(const T*t,T*o){int lab[MAXN],order[MAXN];for(int i=0;i<n;i++)lab[i]=-1;int s0=-1;
 for(int i=0;i<n;i++)if(t->g[0][i]==i){s0=i;break;} lab[s0]=0;order[0]=s0;int cnt=1,q=0;
 while(q<cnt){int x=order[q++];for(int k=0;k<6;k++){int y=t->g[k][x];if(lab[y]<0){lab[y]=cnt;order[cnt++]=y;}}}
 for(int k=0;k<6;k++)for(int i=0;i<n;i++)o->g[k][i]=lab[t->g[k][order[i]]];}
// hash set
T*L;size_t NL=0,CAP;int64_t*H;size_t HS;
static uint64_t hsh(const T*t){uint64_t h=1469598103934665603ULL;const uint8_t*p=(const uint8_t*)t;for(int k=0;k<6;k++)for(int i=0;i<n;i++){h^=t->g[k][i];h*=1099511628211ULL;}return h;}
static int eq(const T*a,const T*b){for(int k=0;k<6;k++)if(memcmp(a->g[k],b->g[k],n))return 0;return 1;}
static int64_t find(const T*t,int ins){uint64_t h=hsh(t)&(HS-1);while(H[h]>=0){if(eq(&L[H[h]],t))return H[h];h=(h+1)&(HS-1);} if(!ins)return -1;
 if(NL>=CAP){fprintf(stderr,"cap\n");exit(1);} L[NL]=*t;H[h]=NL;return NL++;}
static int ctyp_inv_k(const uint8_t*a){int c=0;for(int i=0;i<n;i++){if(a[a[i]]!=i)return -1;if(a[i]>i)c++;}return c;}
static void rinv(int k,uint8_t*a){int p[MAXN];for(int i=0;i<n;i++){p[i]=i;a[i]=i;}for(int i=n-1;i>0;i--){int j=rand()%(i+1);int t=p[i];p[i]=p[j];p[j]=t;}
 for(int t=0;t<k;t++){a[p[2*t]]=p[2*t+1];a[p[2*t+1]]=p[2*t];}}
static int transitive(T*t){int seen[MAXN]={0},st[MAXN],sp=0,c=1;seen[0]=1;st[sp++]=0;while(sp){int x=st[--sp];for(int k=0;k<6;k++){int y=t->g[k][x];if(!seen[y]){seen[y]=1;c++;st[sp++]=y;}}}return c==n;}
int*perm(const W*w){int*P=malloc(sizeof(int)*NL);T u,v;for(size_t i=0;i<NL;i++){u=L[i];wapp(&u,w);canon(&u,&v);int64_t r=find(&v,0);if(r<0){fprintf(stderr,"not closed\n");exit(1);}P[i]=r;}return P;}
int main(int argc,char**argv){n=atoi(argv[1]);for(int i=0;i<6;i++)types[i]=atoi(argv[2+i]);CAP=atol(argv[8]);int nrand=argc>9?atoi(argv[9]):2000;
 L=malloc(sizeof(T)*CAP);HS=1;while(HS<2*CAP)HS<<=1;H=malloc(8*HS);memset(H,-1,8*HS);
 srand(5);T t,c;int tries=0;
 while(1){tries++;for(int k=0;k<5;k++)rinv(types[k],t.g[k]);uint8_t pr[MAXN],x[MAXN];for(int i=0;i<n;i++)pr[i]=i;
  for(int k=0;k<5;k++){mulp(pr,t.g[k],x);memcpy(pr,x,n);} invp(pr,t.g[5]); if(ctyp_inv_k(t.g[5])==types[5]&&transitive(&t))break;}
 canon(&t,&c);find(&c,1);W pure[15];int np=0;for(int j=0;j<6;j++)for(int k=j+1;k<6;k++)pure[np++]=Aw(j,k);
 size_t q=0;while(q<NL){T u=L[q++];for(int g=0;g<15;g++){T v=u,w;wapp(&v,&pure[g]);canon(&v,&w);find(&w,1);}}
 printf("n %d types %d %d %d %d %d %d N %zu\n",n,types[0],types[1],types[2],types[3],types[4],types[5],NL);fflush(stdout);
 // check other random seeds land in set
 int miss=0;for(int s=0;s<20;s++){while(1){for(int k=0;k<5;k++)rinv(types[k],t.g[k]);uint8_t pr[MAXN],x[MAXN];for(int i=0;i<n;i++)pr[i]=i;
  for(int k=0;k<5;k++){mulp(pr,t.g[k],x);memcpy(pr,x,n);} invp(pr,t.g[5]); if(ctyp_inv_k(t.g[5])==types[5]&&transitive(&t))break;}
  canon(&t,&c);if(find(&c,0)<0)miss++;} printf("random seeds missing: %d/20\n",miss);
 W X1=Aw(3,4);W a01=Aw(0,1);wcat(&X1,&a01);
 W R;R.len=0;wpush(&R,1,1);wpush(&R,2,1);wpush(&R,1,1);W R2=R;wcat(&R2,&R);W Ri=winv(&R);
 W RX=R;wcat(&RX,&X1);wcat(&RX,&Ri);
 W D;D.len=0;for(int a=4;a>=1;a--)for(int i=0;i<a;i++)wpush(&D,i,1); // Delta_5
 W S=D;wcat(&S,&Ri);
 int ng=4;const char*nm[4]={"X1","R2","RX1R-","S"};int*P[4];P[0]=perm(&X1);P[1]=perm(&R2);P[2]=perm(&RX);P[3]=perm(&S);
 for(int g=0;g<ng;g++){long f=0;for(size_t i=0;i<NL;i++)f+=P[g][i]==i;printf("fix %s %ld\n",nm[g],f);}
 {W d1=Aw(0,1),d2=Aw(3,4);int*P1=perm(&d1),*P2=perm(&d2);long f1=0,f2=0,f12=0;static long tab[40][40][2];memset(tab,0,sizeof(tab));
  for(size_t i=0;i<NL;i++){int a=P1[i]==i,b=P2[i]==i;f1+=a;f2+=b;f12+=a&&b;
   if(P[0][i]==i){uint8_t x[MAXN],y[MAXN];int o1=1,o2=1;mulp(L[i].g[0],L[i].g[1],x);memcpy(y,x,n);while(1){int id=1;for(int k=0;k<n;k++)if(y[k]!=k)id=0;if(id)break;uint8_t z[MAXN];mulp(y,x,z);memcpy(y,z,n);o1++;}
    mulp(L[i].g[3],L[i].g[4],x);memcpy(y,x,n);while(1){int id=1;for(int k=0;k<n;k++)if(y[k]!=k)id=0;if(id)break;uint8_t z[MAXN];mulp(y,x,z);memcpy(y,z,n);o2++;}
    tab[o1][o2][a&&b]++;}}
  printf("fixD1 %ld fixD2 %ld both %ld\n",f1,f2,f12);for(int a=1;a<40;a++)for(int b=1;b<40;b++)if(tab[a][b][0]||tab[a][b][1])printf(" X1fix ord(h01)=%d ord(h34)=%d : D1D2-fixed %ld  not %ld\n",a,b,tab[a][b][1],tab[a][b][0]);fflush(stdout);}
 // commuting stats for positions (3,4),(0,1)
 long c34=0,c01=0,cb=0;for(size_t i=0;i<NL;i++){uint8_t x[MAXN],y[MAXN];mulp(L[i].g[3],L[i].g[4],x);mulp(L[i].g[4],L[i].g[3],y);int a=!memcmp(x,y,n);
  mulp(L[i].g[0],L[i].g[1],x);mulp(L[i].g[1],L[i].g[0],y);int b=!memcmp(x,y,n);c34+=a;c01+=b;cb+=a&&b;}
 printf("commute34 %ld commute01 %ld both %ld\n",c34,c01,cb);fflush(stdout);
 // random words
 srand(1);int*Q=malloc(sizeof(int)*NL),*Q2=malloc(sizeof(int)*NL);int found=0;
 for(int r=0;r<nrand&&found<6;r++){int len=1+rand()%6;int w[8];for(size_t i=0;i<NL;i++)Q[i]=i;
  for(int k=0;k<len;k++){w[k]=rand()%ng;int*p=P[w[k]];for(size_t i=0;i<NL;i++)Q2[i]=p[Q[i]];int*tmp=Q;Q=Q2;Q2=tmp;}
  long f=0;for(size_t i=0;i<NL;i++)f+=Q[i]==i; if(f%2){found++;printf("odd:");for(int k=0;k<len;k++)printf(" %s",nm[w[k]]);printf(" fix %ld\n",f);fflush(stdout);}}
 if(!found)printf("no odd found\n");
 return 0;}
