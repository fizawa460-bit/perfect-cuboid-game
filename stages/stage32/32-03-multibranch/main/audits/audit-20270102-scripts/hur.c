// Hurwitz count for degree 10, genus 0, classes = involutions with given numbers of transpositions (one class fixed-point-free, k=5).
// usage: hur k_b k_c k_d  (the tuple is tau(1 transp), sigma_a(5, canonical), sigma_b, sigma_c, sigma_d). prints weighted count and class count.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned char P[10];
static P inv[6][5000]; static int ninv[6];
static void geninv(int k){ // all involutions with exactly k transpositions
  int cnt=0; P p; for(int i=0;i<10;i++)p[i]=i;
  // recursive
  void rec(int start,int left,P q){ if(left==0){ memcpy(inv[k][cnt++],q,10); return; }
    int i=start; while(i<10 && q[i]!=i) i++; // first free... need choose subsets: iterate i as smallest of next pair
    for(int a=start;a<10;a++){ if(q[a]!=a) continue; for(int b=a+1;b<10;b++){ if(q[b]!=b) continue; P r; memcpy(r,q,10); r[a]=b; r[b]=a; rec(a+1,left-1,r);} } }
  rec(0,k,p); ninv[k]=cnt; }
static void comp(const unsigned char*p,const unsigned char*q,unsigned char*r){ for(int i=0;i<10;i++) r[i]=p[q[i]]; } // r = p o q
static int ninvol(const unsigned char*p){ int t=0; for(int i=0;i<10;i++){ if(p[p[i]]!=i) return -1; if(p[i]>i) t++; } return t; }
static int transitive(const unsigned char*g[],int ng){ int seen[10]={0},st[10],sp=0; seen[0]=1; st[sp++]=0; int c=1; while(sp){int x=st[--sp]; for(int j=0;j<ng;j++){int y=g[j][x]; if(!seen[y]){seen[y]=1;c++;st[sp++]=y;}}} return c==10; }
static int cent(const unsigned char*g[],int ng){ int cnt=0; for(int t=0;t<10;t++){ int c[10]; for(int i=0;i<10;i++)c[i]=-1; c[0]=t; int st[10],sp=0; st[sp++]=0; int ok=1;
   while(sp&&ok){ int x=st[--sp]; for(int j=0;j<ng;j++){ int y=g[j][x], cy=g[j][c[x]]; if(c[y]<0){c[y]=cy; st[sp++]=y;} else if(c[y]!=cy){ok=0;break;} } }
   if(ok) cnt++; } return cnt; }
int main(int argc,char**argv){
  int kb=atoi(argv[1]),kc=atoi(argv[2]),kd=atoi(argv[3]);
  // kd may equal 0..5 ; generate all needed
  int need[6]={0}; need[1]=need[5]=1; need[kb]=need[kc]=need[kd]=1;
  for(int k=1;k<=5;k++) if(need[k]) geninv(k);
  P sa={1,0,3,2,5,4,7,6,9,8};
  long long N=0,Cs=0,Nall=0;
  for(int ib=0;ib<ninv[kb];ib++) for(int it=0;it<ninv[1];it++){
    P x,z; comp(inv[1][it],sa,x); comp(x,inv[kb][ib],z); // z = tau sa sb ; need sc sd = z^{-1}
    P zi; for(int i=0;i<10;i++) zi[z[i]]=i;
    for(int ic=0;ic<ninv[kc];ic++){ P d; comp(inv[kc][ic],zi,d); // sc^{-1}=sc ; d = sc zi
      if(ninvol(d)!=kd) continue; Nall++;
      const unsigned char* g[5]={inv[1][it],sa,inv[kb][ib],inv[kc][ic],d};
      if(!transitive(g,5)) continue; N++; Cs+=cent(g,5); } }
  double fact=3628800.0;
  printf("k=(1,5,%d,%d,%d): tuples with sa fixed: all %lld transitive %lld ; weighted count %.6f ; classes %.6f\n",kb,kc,kd,Nall,N,945.0*N/fact,945.0*Cs/fact);
  return 0; }
