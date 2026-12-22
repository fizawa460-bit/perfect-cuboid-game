#include "base.h"
// marked-pair test: for nu (fixed), all A configs (X1,X2) and D configs (x1,y,x2), all targets
// A^L(f1,f2,p,q): X1^{-1}p and X1^{-1}q lie in distinct 2-cycles of X2
// D^L(f1,f2,p,q): y fixes x1 p and x1 q
static long long AL[NM][NM][NM][NM],DL[NM][NM][NM][NM];
int main(int argc,char**argv){n=atoi(argv[1]);phi=n%2;capAI=1024;AI=malloc(capAI*sizeof(perm));gen(0,0);
 IV=malloc(sizeof(perm)*(nAI+1));for(long a=0;a<nAI;a++)if(AI[a].b==0)IV[nIV++]=AI[a];
 // parse nu from argv[2..]
 np=0;for(int i=2;i<argc;i++)parts[np++]=atoi(argv[i]);
 int k=0;for(int i=0;i<np;i++){int L=parts[i];for(int j=0;j<L;j++){nu[k+j]=k+(j+1)%L;cyc[k+j]=i;}k+=L;}
 t=np-2+phi;
 memset(AL,0,sizeof AL);memset(DL,0,sizeof DL);long long nA=0,nD=0;
 for(long a=0;a<nAI;a++){if(AI[a].b>t)continue;const unsigned char*X1=AI[a].p;unsigned char iX1[NM],X2[NM];for(int i=0;i<n;i++)iX1[X1[i]]=i;
   comp(X2,iX1,nu);int ff,c4;if(!ctype(X2,&ff,&c4)||ff!=phi||c4!=t-AI[a].b)continue;if(!trans3(X1,X2,0))continue;nA++;
   int fa=0,fb=0;for(int i=0;i<n;i++){if(X1[i]==i)fa=i;if(X2[i]==i)fb=i;}
   for(int p=0;p<n;p++)for(int q=p+1;q<n;q++){if(cyc[p]!=cyc[q])continue;int u=iX1[p],v=iX1[q];
     if(X2[u]==u||X2[v]==v)continue; if(X2[X2[u]]!=u||X2[X2[v]]!=v)continue; if(X2[u]==v)continue; AL[fa][fb][p][q]++;}
 }
 for(long a=0;a<nIV;a++){const unsigned char*x1=IV[a].p;
   for(long b=0;b<nIV;b++){const unsigned char*x2=IV[b].p;unsigned char y[NM],tmp[NM],ix2[NM];
     for(int i=0;i<n;i++)ix2[x2[i]]=i; comp(tmp,nu,ix2); comp(y,x1,tmp);
     int ok=1,cnt=0;for(int i=0;i<n;i++){if(y[y[i]]!=i){ok=0;break;}if(y[i]!=i)cnt++;}
     if(!ok||cnt!=2*t)continue; if(!trans3(x1,y,x2))continue;nD++;
     int c=0,d=0;for(int i=0;i<n;i++){if(x1[i]==i)c=i;if(x2[i]==i)d=i;}
     for(int p=0;p<n;p++)for(int q=p+1;q<n;q++){if(cyc[p]!=cyc[q])continue;int u=x1[p],v=x1[q];if(y[u]==u&&y[v]==v)DL[c][d][p][q]++;}
   }}
 {long long sa=0,sd=0;for(int a=0;a<NM;a++)for(int b=0;b<NM;b++)for(int c=0;c<NM;c++)for(int d=0;d<NM;d++){sa+=AL[a][b][c][d];sd+=DL[a][b][c][d];}printf("sumAL=%lld sumDL=%lld\n",sa,sd);}
 long long bad=0,tot=0,eq=0;double worst=0;
 for(int f1=0;f1<n;f1++)for(int f2=0;f2<n;f2++)for(int p=0;p<n;p++)for(int q=p+1;q<n;q++){long long A=AL[f1][f2][p][q],D=DL[f1][f2][p][q];if(!A&&!D)continue;tot++;
   if(A>D){bad++; if(bad<=5)printf("BAD f1=%d f2=%d p=%d q=%d A=%lld D=%lld samef=%d\n",f1,f2,p,q,A,D,cyc[f1]==cyc[f2]);}
   if(A==D)eq++; if(D&&(double)A/D>worst)worst=(double)A/D;}
 printf("nu");for(int i=0;i<np;i++)printf(" %d",parts[i]);printf(" nA=%lld nD=%lld entries=%lld bad=%lld eq=%lld worst=%.3f\n",nA,nD,tot,bad,eq,worst);
}
