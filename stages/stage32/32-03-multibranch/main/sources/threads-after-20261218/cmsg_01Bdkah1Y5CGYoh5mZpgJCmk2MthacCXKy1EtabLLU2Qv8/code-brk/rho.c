// count s_alt tuples (w,r,g1 fixed,g2) and those where supports of 4-cycles of g1,g2 meet
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int d;
typedef unsigned char u8;
u8 *lst;long nl,cap;
u8 cur[32];int used[32];
void geninv(int k,int pos){ // involutions with exactly k 2-cycles
  // find first unused
  int i=0;while(i<d&&used[i])i++;
  if(i==d){ if(k==0){ if(nl==cap){cap=cap?cap*2:1024;lst=realloc(lst,cap*d);} memcpy(lst+nl*d,cur,d);nl++;} return;}
  int rem=0;for(int j=0;j<d;j++)if(!used[j])rem++;
  // option fixed (only if enough left)
  if(rem-1>=2*k){used[i]=1;cur[i]=i;geninv(k,pos);used[i]=0;}
  if(k>0){used[i]=1;for(int j=i+1;j<d;j++)if(!used[j]){used[j]=1;cur[i]=j;cur[j]=i;geninv(k-1,pos);used[j]=0;}used[i]=0;}
}
int main(int argc,char**argv){
  d=atoi(argv[1]);int a=atoi(argv[2]);int m=(d-1)/2,r=m-a;int e,od;if(a%2==0){e=a;od=r;}else{e=r;od=a;}
  // o list
  nl=0;cap=0;lst=0;memset(used,0,sizeof used);geninv(m,0);u8*O=lst;long nO=nl;
  nl=0;cap=0;lst=0;memset(used,0,sizeof used);geninv(od,0);u8*R=lst;long nR=nl;
  // g1: 4-cycles (4i,4i+1,4i+2,4i+3) i<e/2, then 2-cycles, fixed last
  u8 g1[32];int p=0;for(int i=0;i<e/2;i++){g1[p]=p+1;g1[p+1]=p+2;g1[p+2]=p+3;g1[p+3]=p;p+=4;}
  while(p+1<d){g1[p]=p+1;g1[p+1]=p;p+=2;} g1[p]=p;
  int in1[32]={0};for(int i=0;i<2*e;i++)in1[i]=1;
  long tot=0,meet=0;long hist[64]={0};
  for(long x=0;x<nO;x++){u8*w=O+x*d;
    for(long y=0;y<nR;y++){u8*rr=R+y*d;
      // product w*rr*g1 as function composition: apply g1 first? use h(i)=w[rr[g1[i]]]; g2 = h^{-1}
      u8 h[32];for(int i=0;i<d;i++)h[i]=w[rr[g1[i]]];
      // cycle type of h (same as g2)
      int seen[32]={0};int c4=0,c2=0,c1=0,bad=0;int in2[32]={0};
      for(int i=0;i<d&&!bad;i++)if(!seen[i]){int L=0,j=i;while(!seen[j]){seen[j]=1;j=h[j];L++;}
        if(L==4){c4++;j=i;do{in2[j]=1;j=h[j];}while(j!=i);}else if(L==2)c2++;else if(L==1)c1++;else bad=1;}
      if(bad||c4!=e/2||c1!=1)continue;
      // transitivity of <w,rr,g1>
      int comp[32];for(int i=0;i<d;i++)comp[i]=-1;int st[32],sp=0;comp[0]=0;st[sp++]=0;int cnt=1;
      while(sp){int v=st[--sp];int nb[3]={w[v],rr[v],g1[v]};for(int t=0;t<3;t++)if(comp[nb[t]]<0){comp[nb[t]]=0;st[sp++]=nb[t];cnt++;}}
      if(cnt!=d)continue;
      tot++;int k=0;for(int i=0;i<d;i++)if(in1[i]&&in2[i])k++;if(k)meet++;hist[k]++;
    }}
  printf("d=%d a=%d e=%d od=%d nO=%ld nR=%ld fixed-g1 count=%ld meet=%ld rho=%.4f hist:",d,a,e,od,nO,nR,tot,meet,(double)meet/tot);
  for(int k=0;k<=2*e;k++)printf(" %ld",hist[k]);printf("\n");
}
