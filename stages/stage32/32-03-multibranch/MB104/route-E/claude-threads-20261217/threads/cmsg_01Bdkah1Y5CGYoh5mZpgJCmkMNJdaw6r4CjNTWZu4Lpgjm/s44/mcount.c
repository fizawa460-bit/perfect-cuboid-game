// For alt tuples (X1 fixed, X2, z, w) with X1 X2 z w = 1, z in o, w in T_od, transitive:
// accumulate count and distribution of M(X1,X2) = #choices of diagonals (y1 from X1's 4-cycles, y2 from X2's) with disjoint supports.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int n,e,od,m;
typedef struct {unsigned char p[16];} perm;
perm *X,*O;int nX=0,nO=0,capX,capO;
void cyctype(const unsigned char*p,int*c){memset(c,0,sizeof(int)*17);int seen[16]={0};for(int i=0;i<n;i++)if(!seen[i]){int l=0,j=i;while(!seen[j]){seen[j]=1;j=p[j];l++;}c[l]++;}}
int isX(const unsigned char*p){int c[17];cyctype(p,c);return c[4]==e/2&&c[2]==m-e&&c[1]==1;}
int isO(const unsigned char*p){int c[17];cyctype(p,c);return c[2]==m&&c[1]==1;}
int isT(const unsigned char*p,int k){int c[17];cyctype(p,c);return c[2]==k&&c[1]==n-2*k;}
unsigned char cur[16];int used[16];
void gen(int i){ if(i==n){ if(isX(cur)){if(nX==capX){capX*=2;X=realloc(X,capX*sizeof(perm));}memcpy(X[nX++].p,cur,16);} if(isO(cur)){if(nO==capO){capO*=2;O=realloc(O,capO*sizeof(perm));}memcpy(O[nO++].p,cur,16);} return;}
 for(int v=0;v<n;v++)if(!used[v]){ // prune: involution-ish? keep general
   used[v]=1;cur[i]=v;gen(i+1);used[v]=0;}}
// diagonals of 4-cycles: for cycle (a b c d): diagonals {a,c},{b,d}
int diags(const unsigned char*p,int D[][2][2]){int k=0;int seen[16]={0};for(int i=0;i<n;i++)if(!seen[i]){int a=i,b=p[a],c=p[b],d=p[c];int l=0,j=i;while(!seen[j]){seen[j]=1;j=p[j];l++;}if(l==4){D[k][0][0]=a;D[k][0][1]=c;D[k][1][0]=b;D[k][1][1]=d;k++;}}return k;}
int Mval(const unsigned char*x1,const unsigned char*x2){int D1[8][2][2],D2[8][2][2];int k1=diags(x1,D1),k2=diags(x2,D2);int cnt=0;
 for(int s1=0;s1<(1<<k1);s1++){unsigned mask1=0;for(int i=0;i<k1;i++){int c=(s1>>i)&1;mask1|=1u<<D1[i][c][0];mask1|=1u<<D1[i][c][1];}
  for(int s2=0;s2<(1<<k2);s2++){unsigned mask2=0;for(int i=0;i<k2;i++){int c=(s2>>i)&1;mask2|=1u<<D2[i][c][0];mask2|=1u<<D2[i][c][1];}
   if(!(mask1&mask2))cnt++;}}return cnt;}
int transitive(const unsigned char**gs,int k){int comp[16];for(int i=0;i<n;i++)comp[i]=i;int changed=1;
 // union-find
 int par[16];for(int i=0;i<n;i++)par[i]=i;
 for(int g=0;g<k;g++)for(int i=0;i<n;i++){int a=i,b=gs[g][i];while(par[a]!=a)a=par[a];while(par[b]!=b)b=par[b];if(a!=b)par[a]=b;}
 int r=-1;for(int i=0;i<n;i++){int a=i;while(par[a]!=a)a=par[a];if(r<0)r=a;else if(a!=r)return 0;}return 1;}
int main(int argc,char**argv){n=atoi(argv[1]);e=atoi(argv[2]);m=(n-1)/2;od=m-e;
 capX=1024;capO=1024;X=malloc(capX*sizeof(perm));O=malloc(capO*sizeof(perm));gen(0);
 fprintf(stderr,"nX %d nO %d\n",nX,nO);
 const unsigned char*X1=X[0].p; long long hist[300]={0};long long tot=0,sumM=0;
 unsigned char g[16],inv[16],w[16];
 for(int a=0;a<nX;a++){const unsigned char*X2=X[a].p;
   // h = X1 X2 as composition: apply X2 first? use convention (pq)(i)=q[p[i]] : first p then q
   unsigned char h[16];for(int i=0;i<n;i++)h[i]=X2[X1[i]];
   // need z w = h^{-1}: w = z^{-1} h^{-1} -> with conv (zw)(i)=w[z[i]]; w[z[i]]=hinv[i] => w[j]=hinv[z^{-1}(j)]=hinv[z[j]] (z involution)
   for(int i=0;i<n;i++)inv[h[i]]=i;
   int Mv=-1;
   for(int b=0;b<nO;b++){const unsigned char*z=O[b].p;for(int j=0;j<n;j++)w[j]=inv[z[j]];
     if(!isT(w,od))continue;
     const unsigned char*gs[4]={X1,X2,z,w};if(!transitive(gs,4))continue;
     if(Mv<0)Mv=Mval(X1,X2);hist[Mv]++;tot++;sumM+=Mv;}
 }
 printf("n %d e %d tuples(X1 fixed) %lld sumM %lld  ratio sumM/tot %.4f\n",n,e,tot,sumM,(double)sumM/tot);
 for(int i=0;i<300;i++)if(hist[i])printf(" M=%d: %lld\n",i,hist[i]);
}
