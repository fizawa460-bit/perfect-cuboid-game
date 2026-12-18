// per target: nu from parts, f1 = first point of cycle I, f2 = first point of cycle J.
// counts A_{k1k2}, D_{m1m2} (k,m in {1,2,other}) and totals.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define NM 20
int n,t,f1,f2;int nu[NM],inu[NM];
int clen(const int*p,int x){int l=1,j=p[x];while(j!=x){j=p[j];l++;}return l;}
int trans(const int*a,const int*b,const int*c){int seen[NM]={0},st[NM],sp=0;seen[0]=1;st[sp++]=0;int cnt=1;
 while(sp){int x=st[--sp];int nb[3]={a[x],b[x],c?c[x]:a[x]};for(int k=0;k<3;k++)if(!seen[nb[k]]){seen[nb[k]]=1;cnt++;st[sp++]=nb[k];}}return cnt==n;}
long long AK[3][3],DK[3][3],Atot,Dtot;
int X1[NM];
void evalA(){int X2[NM];int iX1[NM];for(int i=0;i<n;i++)iX1[X1[i]]=i;for(int i=0;i<n;i++)X2[i]=iX1[nu[i]]; // X1 X2 = nu, X2 first
 // X2 must fix f2 only, cycles in {1,2,4}, 4-cycles count = t - b1
 int seen[NM]={0},fx=0,c4=0;for(int i=0;i<n;i++)if(!seen[i]){int l=0,j=i;while(!seen[j]){seen[j]=1;j=X2[j];l++;}if(l==1){fx++;if(i!=f2)return;}else if(l==4)c4++;else if(l!=2)return;}
 if(fx!=1)return;
 int b1=0;memset(seen,0,sizeof seen);for(int i=0;i<n;i++)if(!seen[i]){int l=0,j=i;while(!seen[j]){seen[j]=1;j=X1[j];l++;}if(l==4)b1++;}
 if(b1+c4!=t)return; if(!trans(X1,X2,0))return;
 Atot++; int k1=clen(X2,f1)==4?1:(clen(X1,X2[f1])==4?2:0); int k2=clen(X1,f2)==4?1:(clen(X2,X1[f2])==4?2:0); AK[k1][k2]++;}
int used[NM];
void genA(){int i=0;while(i<n&&used[i])i++;if(i==n){evalA();return;}
 for(int j=i+1;j<n;j++)if(!used[j]){X1[i]=j;X1[j]=i;used[i]=used[j]=1;genA();used[i]=used[j]=0;}
 for(int a=i+1;a<n;a++)if(!used[a])for(int b=i+1;b<n;b++)if(b!=a&&!used[b])for(int c=i+1;c<n;c++)if(c!=a&&c!=b&&!used[c]){
   X1[i]=a;X1[a]=b;X1[b]=c;X1[c]=i;used[i]=used[a]=used[b]=used[c]=1;genA();used[i]=used[a]=used[b]=used[c]=0;}}
// D: involutions fixing exactly f
int (*IV1)[NM],(*IV2)[NM];long nI1,nI2,cap;int g[NM];
void genI(int fp,int (**arr)[NM],long*cnt){int i=0;while(i<n&&used[i])i++;if(i==n){memcpy((*arr)[*cnt],g,sizeof g);(*cnt)++;return;}
 for(int j=i+1;j<n;j++)if(!used[j]){g[i]=j;g[j]=i;used[i]=used[j]=1;genI(fp,arr,cnt);used[i]=used[j]=0;}}
int main(int argc,char**argv){n=atoi(argv[1]);int np=argc-4;int parts[NM];for(int q=0;q<np;q++)parts[q]=atoi(argv[2+q]);
 int I=atoi(argv[argc-2]),J=atoi(argv[argc-1]);int k=0,st[NM];for(int q=0;q<np;q++){st[q]=k;for(int j=0;j<parts[q];j++)nu[k+j]=k+(j+1)%parts[q];k+=parts[q];}
 if(k!=n){fprintf(stderr,"bad n\n");return 1;} f1=st[I];f2=st[J];t=np-1;
 memset(used,0,sizeof used);X1[f1]=f1;used[f1]=1;genA();
 long sz=1;for(int q=n-2;q>0;q-=2)sz*=q; IV1=malloc(sizeof(int[NM])*sz);IV2=malloc(sizeof(int[NM])*sz);
 memset(used,0,sizeof used);g[f1]=f1;used[f1]=1;nI1=0;genI(f1,&IV1,&nI1);
 memset(used,0,sizeof used);g[f2]=f2;used[f2]=1;nI2=0;genI(f2,&IV2,&nI2);
 for(long a=0;a<nI1;a++){int*x1=IV1[a];for(long b=0;b<nI2;b++){int*x2=IV2[b];int y[NM],ok=1,cnt=0;
   for(int i=0;i<n;i++)y[i]=x1[nu[x2[i]]];  // x1 y x2 = nu with x2 first: y = x1 nu x2 (involutions)
   for(int i=0;i<n;i++){if(y[y[i]]!=i){ok=0;break;}if(y[i]!=i)cnt++;}
   if(!ok||cnt!=2*t)continue;if(!trans(x1,y,x2))continue;Dtot++;
   int m1=y[f1]!=f1?1:(y[x2[f1]]!=x2[f1]?2:0);int m2=y[f2]!=f2?1:(y[x1[f2]]!=x1[f2]?2:0);DK[m1][m2]++;}}
 printf("P");for(int q=0;q<np;q++)if(q!=I&&q!=J)printf(" %d",parts[q]);printf(" | %d %d",parts[I],parts[J]);
 for(int a=1;a<3;a++)for(int b=1;b<3;b++)printf(" A%d%d %lld",a,b,AK[a][b]);
 for(int a=1;a<3;a++)for(int b=1;b<3;b++)printf(" D%d%d %lld",a,b,DK[a][b]);
 printf(" A %lld D %lld\n",Atot,Dtot);}
