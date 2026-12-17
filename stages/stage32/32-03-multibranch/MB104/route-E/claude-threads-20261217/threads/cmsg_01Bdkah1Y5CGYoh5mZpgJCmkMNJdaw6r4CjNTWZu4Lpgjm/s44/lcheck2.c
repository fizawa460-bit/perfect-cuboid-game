// Hall-weight check for the injection alt -> adj.
// Convention: product "first left": (pq)[i]=q[p[i]].  X1 = x1 then y1, X2 = y2 then x2.
// For each pair (X1 fixed, X2) occurring in a transitive alt tuple, compute
// W = sum over diagonal choices (d1 from X1, d2 from X2, disjoint supports) of 1/c,
// c = #splits of y=d1d2 (e transpositions) into halves (y1',y2') with x1 y1' in X and y2' x2 in X.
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
 for(int v=0;v<n;v++)if(!used[v]){used[v]=1;cur[i]=v;gen(i+1);used[v]=0;}}
int diags(const unsigned char*p,int D[][2][2]){int k=0;int seen[16]={0};for(int i=0;i<n;i++)if(!seen[i]){int a=i,b=p[a],c=p[b],d=p[c];int l=0,j=i;while(!seen[j]){seen[j]=1;j=p[j];l++;}if(l==4){D[k][0][0]=a;D[k][0][1]=c;D[k][1][0]=b;D[k][1][1]=d;k++;}}return k;}
int transitive(const unsigned char**gs,int k){int par[16];for(int i=0;i<n;i++)par[i]=i;
 for(int g=0;g<k;g++)for(int i=0;i<n;i++){int a=i,b=gs[g][i];while(par[a]!=a)a=par[a];while(par[b]!=b)b=par[b];if(a!=b)par[a]=b;}
 int r=-1;for(int i=0;i<n;i++){int a=i;while(par[a]!=a)a=par[a];if(r<0)r=a;else if(a!=r)return 0;}return 1;}
void applyT(unsigned char*p,int nt,int T[][2]){/* p := p then T (T involution product of disjoint transp)*/ unsigned char t[16];for(int i=0;i<n;i++)t[i]=i;for(int k=0;k<nt;k++){t[T[k][0]]=T[k][1];t[T[k][1]]=T[k][0];}for(int i=0;i<n;i++)p[i]=t[p[i]];}
void Tapply(unsigned char*p,int nt,int T[][2]){/* p := T then p */ unsigned char t[16],q[16];for(int i=0;i<n;i++)t[i]=i;for(int k=0;k<nt;k++){t[T[k][0]]=T[k][1];t[T[k][1]]=T[k][0];}for(int i=0;i<n;i++)q[i]=p[t[i]];memcpy(p,q,16);}
double Wval(const unsigned char*X1,const unsigned char*X2,int*Mout,int*badcheck){
 int D1[8][2][2],D2[8][2][2];int k1=diags(X1,D1),k2=diags(X2,D2);double W=0;int M=0;
 for(int s1=0;s1<(1<<k1);s1++){int T1[8][2];unsigned mask1=0;for(int i=0;i<k1;i++){int c=(s1>>i)&1;T1[i][0]=D1[i][c][0];T1[i][1]=D1[i][c][1];mask1|=1u<<T1[i][0]|1u<<T1[i][1];}
  for(int s2=0;s2<(1<<k2);s2++){int T2[8][2];unsigned mask2=0;for(int i=0;i<k2;i++){int c=(s2>>i)&1;T2[i][0]=D2[i][c][0];T2[i][1]=D2[i][c][1];mask2|=1u<<T2[i][0]|1u<<T2[i][1];}
   if(mask1&mask2)continue; M++;
   // x1 = X1 then d1 ; x2 = d2 then X2
   unsigned char x1[16],x2[16];memcpy(x1,X1,16);applyT(x1,k1,T1);memcpy(x2,X2,16);Tapply(x2,k2,T2);
   if(!isO(x1)||!isO(x2)){*badcheck=1;}
   // y = all transpositions
   int Y[16][2];for(int i=0;i<k1;i++){Y[i][0]=T1[i][0];Y[i][1]=T1[i][1];}for(int i=0;i<k2;i++){Y[k1+i][0]=T2[i][0];Y[k1+i][1]=T2[i][1];}
   int ee=k1+k2;int c=0;
   for(int S=0;S<(1<<ee);S++){if(__builtin_popcount(S)!=e/2)continue;
     int A[8][2],B[8][2];int na=0,nb=0;for(int i=0;i<ee;i++){if((S>>i)&1){A[na][0]=Y[i][0];A[na][1]=Y[i][1];na++;}else{B[nb][0]=Y[i][0];B[nb][1]=Y[i][1];nb++;}}
     unsigned char q1[16],q2[16];memcpy(q1,x1,16);applyT(q1,na,A);memcpy(q2,x2,16);Tapply(q2,nb,B);
     if(isX(q1)&&isX(q2))c++;}
   W+=1.0/c;}}
 *Mout=M;return W;}

int Monly(const unsigned char*X1,const unsigned char*X2){int D1[8][2][2],D2[8][2][2];int k1=diags(X1,D1),k2=diags(X2,D2);int M=0;
 for(int s1=0;s1<(1<<k1);s1++){unsigned mask1=0;for(int i=0;i<k1;i++){int c=(s1>>i)&1;mask1|=1u<<D1[i][c][0]|1u<<D1[i][c][1];}
  for(int s2=0;s2<(1<<k2);s2++){unsigned mask2=0;for(int i=0;i<k2;i++){int c=(s2>>i)&1;mask2|=1u<<D2[i][c][0]|1u<<D2[i][c][1];}
   if(!(mask1&mask2))M++;}}return M;}
// for e=2 only: returns M, and fills P = number of edges whose other preimage has M==1, Q = number of edges with c==1, R[k]=edges whose other preimage has M==k
void analyze(const unsigned char*X1,const unsigned char*X2,int*Mo,int*P,int*Q,int*mins){
 int D1[8][2][2],D2[8][2][2];int k1=diags(X1,D1),k2=diags(X2,D2);int M=0;*P=0;*Q=0;*mins=99;
 for(int s1=0;s1<2;s1++)for(int s2=0;s2<2;s2++){int a0=D1[0][s1][0],a1=D1[0][s1][1],b0=D2[0][s2][0],b1=D2[0][s2][1];
   if(a0==b0||a0==b1||a1==b0||a1==b1)continue;M++;
   int T1[1][2]={{a0,a1}},T2[1][2]={{b0,b1}};
   unsigned char x1[16],x2[16],q1[16],q2[16];memcpy(x1,X1,16);applyT(x1,1,T1);memcpy(x2,X2,16);Tapply(x2,1,T2);
   memcpy(q1,x1,16);applyT(q1,1,T2);memcpy(q2,x2,16);Tapply(q2,1,T1);
   if(isX(q1)&&isX(q2)){int Mp=Monly(q1,q2);if(Mp==1)(*P)++;if(Mp<*mins)*mins=Mp;}else (*Q)++;}
 *Mo=M;}


int ind(const unsigned char*p,unsigned mask){int seen[16]={0};int s=0;for(int i=0;i<n;i++)if(((mask>>i)&1)&&!seen[i]){int l=0,j=i;while(!seen[j]){seen[j]=1;j=p[j];l++;}s+=l-1;}return s;}
int genus0(const unsigned char*A,const unsigned char*B){unsigned char h[16];for(int i=0;i<n;i++)h[i]=B[A[i]];
 int comp[16];for(int i=0;i<n;i++)comp[i]=-1;int nc=0;
 for(int i=0;i<n;i++)if(comp[i]<0){int st[16],sp=0;st[sp++]=i;comp[i]=nc;while(sp){int x=st[--sp];int nb[2]={A[x],B[x]};for(int k=0;k<2;k++)if(comp[nb[k]]<0){comp[nb[k]]=nc;st[sp++]=nb[k];}
   for(int y=0;y<n;y++)if(comp[y]<0&&(A[y]==x||B[y]==x)){comp[y]=nc;st[sp++]=y;}}nc++;}
 for(int c=0;c<nc;c++){unsigned mask=0;int sz=0;for(int i=0;i<n;i++)if(comp[i]==c){mask|=1u<<i;sz++;}
   int s=ind(A,mask)+ind(B,mask)+ind(h,mask); if(s!=2*sz-2)return 0;}
 return 1;}
typedef struct {unsigned char a[16],b[16];} pair;
// edges of pair (e=2): returns M, Q, and partners (valid other-preimage pairs) in out[], count np
int edges(const unsigned char*X1,const unsigned char*X2,int*Q,pair*out,int*np){
 int D1[8][2][2],D2[8][2][2];diags(X1,D1);diags(X2,D2);int M=0;*Q=0;*np=0;
 for(int s1=0;s1<2;s1++)for(int s2=0;s2<2;s2++){int a0=D1[0][s1][0],a1=D1[0][s1][1],b0=D2[0][s2][0],b1=D2[0][s2][1];
   if(a0==b0||a0==b1||a1==b0||a1==b1)continue;M++;
   int T1[1][2]={{a0,a1}},T2[1][2]={{b0,b1}};
   unsigned char x1[16],x2[16],q1[16],q2[16];memcpy(x1,X1,16);applyT(x1,1,T1);memcpy(x2,X2,16);Tapply(x2,1,T2);
   memcpy(q1,x1,16);applyT(q1,1,T2);memcpy(q2,x2,16);Tapply(q2,1,T1);
   if(isX(q1)&&isX(q2)&&genus0(q1,q2)){memcpy(out[*np].a,q1,16);memcpy(out[*np].b,q2,16);(*np)++;}else (*Q)++;}
 return M;}
int isdef(const unsigned char*A,const unsigned char*B){int Q,np;pair o[4];int M=edges(A,B,&Q,o,&np);return M==1&&Q==0;}
int isrelay(const unsigned char*A,const unsigned char*B){int Q,np;pair o[4];int M=edges(A,B,&Q,o,&np);return M==2&&Q==0;}

// direct generator of class X for e=2: one 4-cycle, one fixed point, rest perfect matching
unsigned char gX[16];
void matchrest(unsigned mask){ int i=0;while(i<n&&((mask>>i)&1))i++; if(i==n){ if(nX==capX){capX*=2;X=realloc(X,capX*sizeof(perm));}memcpy(X[nX++].p,gX,16);return;}
 for(int j=i+1;j<n;j++)if(!((mask>>j)&1)){gX[i]=j;gX[j]=i;matchrest(mask|1u<<i|1u<<j);} }
void genX2(){ for(int f=0;f<n;f++){ for(int a=0;a<n;a++)for(int b=0;b<n;b++)for(int c=0;c<n;c++)for(int d=0;d<n;d++){
   int s[4]={a,b,c,d};int ok=1;for(int x=0;x<4;x++){if(s[x]==f)ok=0;for(int y=x+1;y<4;y++)if(s[x]==s[y])ok=0;} if(!ok)continue;
   if(!(a<b&&a<c&&a<d))continue; // a = min, cyclic orders: 6 with a first
   gX[f]=f;gX[a]=b;gX[b]=c;gX[c]=d;gX[d]=a; matchrest(1u<<f|1u<<a|1u<<b|1u<<c|1u<<d);} } }
int main(int argc,char**argv){n=atoi(argv[1]);e=2;m=(n-1)/2;od=m-e;
 capX=1<<20;X=malloc(capX*sizeof(perm));genX2();fprintf(stderr,"nX %d\n",nX);
 const unsigned char*X1=X[0].p;
 long long cntcls[3]={0},fail=0,m0=0,defdef=0,relayrelay=0,relaydef=0;long long hist[5][5][8];memset(hist,0,sizeof hist);
 for(int a=0;a<nX;a++){const unsigned char*X2=X[a].p;
   int Q,np;pair pr[4];int M=edges(X1,X2,&Q,pr,&np);
   if(!genus0(X1,X2))continue; if(M==0){m0++;continue;}
   int cls=(M==1&&Q==0)?0:((M==2&&Q==0)?1:2);cntcls[cls]++;
   int demand=0;
   for(int k=0;k<np;k++){ int Qp,npp;pair pp[4];int Mp=edges(pr[k].a,pr[k].b,&Qp,pp,&npp);
      int cp=(Mp==1&&Qp==0)?0:((Mp==2&&Qp==0)?1:2);
      if(cp==0){demand++; if(cls==0)defdef++; if(cls==1){ // relay receiving: check its other partner
           for(int t=0;t<np;t++){if(t==k)continue; int Q3,n3;pair p3[4];int M3=edges(pr[t].a,pr[t].b,&Q3,p3,&n3);int c3=(M3==1&&Q3==0)?0:((M3==2&&Q3==0)?1:2); if(c3==1)relayrelay++; if(c3==0)relaydef++;}}}
      else if(cp==1){ for(int t=0;t<npp;t++){ if(memcmp(pp[t].a,X1,n)==0&&memcmp(pp[t].b,X2,n)==0)continue;
             int Q3,n3;pair p3[4];int M3=edges(pp[t].a,pp[t].b,&Q3,p3,&n3); if(M3==1&&Q3==0){ if(cls==2)demand++; }}}}
   if(cls==2){double s=Q+(M-Q)/2.0-1; if(s<demand/2.0-1e-9){fail++; if(fail<4){printf("FAIL M=%d Q=%d demand=%d X2=",M,Q,demand);for(int i=0;i<n;i++)printf("%d ",X2[i]);printf("\n");}} hist[M][Q][demand]++;}
 }
 printf("n %d: pairs %d M0 %lld deficit %lld relay %lld other %lld | FAIL %lld defdef %lld relay->(relay) %lld relay->(deficit) %lld\n",n,nX,m0,cntcls[0],cntcls[1],cntcls[2],fail,defdef,relayrelay,relaydef);
 for(int M=0;M<5;M++)for(int Q=0;Q<5;Q++)for(int d=0;d<8;d++)if(hist[M][Q][d])printf(" other M=%d Q=%d demand=%d: %lld\n",M,Q,d,hist[M][Q][d]);
}
