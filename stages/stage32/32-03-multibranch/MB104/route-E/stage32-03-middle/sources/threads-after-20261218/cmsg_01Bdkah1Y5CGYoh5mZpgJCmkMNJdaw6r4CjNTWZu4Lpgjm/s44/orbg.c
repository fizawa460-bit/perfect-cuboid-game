// per-orbit check: for each cycle type nu of S_n (single orbit required),
// A = #(X1,X2): X1 then X2 = nu, X1,X2 cycles in {1,2,4} with exactly phi fixed points each, total 4-cycles t, <X1,X2> transitive
// D = #(x1,y,x2): x1 then y then x2 = nu, x1,x2 involutions with phi fixed pts, y = t disjoint transpositions, transitive
// t = f - 2 + phi  (genus 0), f = #cycles of nu.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define NM 16
int n,phi,GG;
typedef struct{unsigned char p[NM];}perm;
perm *AI;long nAI=0,capAI;int *AIb; perm *IV;long nIV=0,capIV;
unsigned char g[NM];int curb;
void pushAI(){if(nAI==capAI){capAI*=2;AI=realloc(AI,capAI*sizeof(perm));AIb=realloc(AIb,capAI*sizeof(int));}memcpy(AI[nAI].p,g,NM);AIb[nAI]=curb;nAI++;}
// generate all perms with cycles in {1,2,4}, exactly phi fixed points
void gen(unsigned mask,int fixed){int i=0;while(i<n&&((mask>>i)&1))i++;if(i==n){if(fixed==phi)pushAI();return;}
 if(fixed<phi){g[i]=i;gen(mask|1u<<i,fixed+1);}
 for(int j=i+1;j<n;j++)if(!((mask>>j)&1)){g[i]=j;g[j]=i;gen(mask|1u<<i|1u<<j,fixed);}
 // 4-cycles with i as min: i->a->b->c->i
 for(int a=i+1;a<n;a++)if(!((mask>>a)&1))for(int b=i+1;b<n;b++)if(b!=a&&!((mask>>b)&1))for(int c=i+1;c<n;c++)if(c!=a&&c!=b&&!((mask>>c)&1)){
   g[i]=a;g[a]=b;g[b]=c;g[c]=i;curb++;gen(mask|1u<<i|1u<<a|1u<<b|1u<<c,fixed);curb--;}}
int n4(const unsigned char*p){int c=0;char s[NM]={0};for(int i=0;i<n;i++)if(!s[i]){int l=0,j=i;while(!s[j]){s[j]=1;j=p[j];l++;}if(l==4)c++;}return c;}
int isAIp(const unsigned char*p,int want4){int f=0,c4=0;char s[NM]={0};for(int i=0;i<n;i++)if(!s[i]){int l=0,j=i;while(!s[j]){s[j]=1;j=p[j];l++;}if(l==1)f++;else if(l==4)c4++;else if(l!=2)return 0;}return f==phi&&c4==want4;}
int trans3(const unsigned char*a,const unsigned char*b,const unsigned char*c){unsigned seen=1;int st[NM],sp=0;st[sp++]=0;
 while(sp){int x=st[--sp];int nb[3]={a[x],b[x],c?c[x]:a[x]};for(int k=0;k<3;k++)if(!((seen>>nb[k])&1)){seen|=1u<<nb[k];st[sp++]=nb[k];}}return seen==(1u<<n)-1;}
int parts[NM],np;unsigned char nu[NM];
long long totA=0,totD=0;int fails=0;
void doclass(){ // build nu from parts
 int k=0;for(int i=0;i<np;i++){int L=parts[i];for(int j=0;j<L;j++)nu[k+j]=k+(j+1)%L;k+=L;}
 int f=np;int t=f-2+phi+2*GG;if(t<0)return;
 unsigned char inu[NM];for(int i=0;i<n;i++)inu[nu[i]]=i;
 long long A=0,D=0;
 for(long a=0;a<nAI;a++){if(AIb[a]>t)continue;const unsigned char*X1=AI[a].p;unsigned char iX1[NM],X2[NM];for(int i=0;i<n;i++)iX1[X1[i]]=i;
   for(int j=0;j<n;j++)X2[j]=nu[iX1[j]]; // X1 then X2 = nu : X2[X1[i]]=nu[i]
   if(isAIp(X2,t-AIb[a])&&trans3(X1,X2,0))A++;}
 // D: y[i] = x2[nu[x1[i]]]  (x1 then y then x2 = nu with involutions => y = x1 then nu then x2)
 for(long a=0;a<nIV;a++){const unsigned char*x1=IV[a].p;unsigned char nx[NM];for(int i=0;i<n;i++)nx[i]=nu[x1[i]];
   for(long b=0;b<nIV;b++){const unsigned char*x2=IV[b].p;unsigned char y[NM];int ok=1,cnt=0;
     for(int i=0;i<n&&ok;i++){y[i]=x2[nx[i]];}
     for(int i=0;i<n;i++){if(y[y[i]]!=i){ok=0;break;}if(y[i]!=i)cnt++;}
     if(!ok||cnt!=2*t)continue; if(trans3(x1,y,x2))D++;}}
 if(A||D){printf("nu=(");for(int i=0;i<np;i++)printf("%d%s",parts[i],i<np-1?",":"");printf(") t=%d A=%lld D=%lld %s\n",t,A,D,A<=D?(A==D?"EQ":"OK"):"FAIL");if(A>D)fails++;totA+=A;totD+=D;}
}
void partsgen(int rem,int maxp){if(rem==0){doclass();return;}for(int p=(rem<maxp?rem:maxp);p>=1;p--){parts[np++]=p;partsgen(rem-p,p);np--;}}
int main(int argc,char**argv){n=atoi(argv[1]);GG=atoi(argv[2]);phi=n%2;capAI=1024;AI=malloc(capAI*sizeof(perm));AIb=malloc(capAI*sizeof(int));
 gen(0,0);
 capIV=1024;IV=malloc(capIV*sizeof(perm));for(long a=0;a<nAI;a++)if(AIb[a]==0){if(nIV==capIV){capIV*=2;IV=realloc(IV,capIV*sizeof(perm));}IV[nIV++]=AI[a];}
 fprintf(stderr,"n=%d AI %ld IV %ld\n",n,nAI,nIV);
 partsgen(n,n);printf("n=%d fails %d totA %lld totD %lld\n",n,fails,totA,totD);}
