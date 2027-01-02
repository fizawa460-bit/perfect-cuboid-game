// Hurwitz class counts for degree m (3..5), 6 branch points, each monodromy an involution-type (transpositions count k_i in {0,1,2}),
// sum k_i = 2m-2, product 1, transitive. Input: m k1..k6 ; prints weighted and class counts.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int m; int cls[3][200][6]; int ncls[3];
void gen(){ // all involutions of {0..m-1} with exactly k transpositions
  int p[6]; for(int k=0;k<3;k++) ncls[k]=0;
  int perm[6]; // brute force over all permutations
  int idx[6]; for(int i=0;i<m;i++) idx[i]=i;
  // iterate all m! permutations via Heap's? simpler: nested loops up to m=5
  int a[6];
  for(a[0]=0;a[0]<m;a[0]++)for(a[1]=0;a[1]<(m>1?m:1);a[1]++)for(a[2]=0;a[2]<(m>2?m:1);a[2]++)for(a[3]=0;a[3]<(m>3?m:1);a[3]++)for(a[4]=0;a[4]<(m>4?m:1);a[4]++){
    int used[6]={0},ok=1; for(int i=0;i<m;i++){ if(used[a[i]]){ok=0;break;} used[a[i]]=1; } if(!ok) continue;
    int t=0; for(int i=0;i<m;i++){ if(a[a[i]]!=i){ok=0;break;} if(a[i]>i) t++; } if(!ok||t>2) continue;
    memcpy(cls[t][ncls[t]++],a,sizeof(int)*6); }
}
int K[6]; long long N=0,C=0;
int cur[6][6];
int transitive(){ int seen[6]={0},st[6],sp=0,c=1; seen[0]=1; st[sp++]=0; while(sp){int x=st[--sp]; for(int j=0;j<6;j++){int y=cur[j][x]; if(!seen[y]){seen[y]=1;c++;st[sp++]=y;}}} return c==m; }
int cent(){ int cnt=0; for(int t=0;t<m;t++){ int c[6]; for(int i=0;i<m;i++)c[i]=-1; c[0]=t; int st[6],sp=0,ok=1; st[sp++]=0;
  while(sp&&ok){ int x=st[--sp]; for(int j=0;j<6;j++){ int y=cur[j][x], cy=cur[j][c[x]]; if(c[y]<0){c[y]=cy;st[sp++]=y;} else if(c[y]!=cy){ok=0;break;} } } if(ok) cnt++; } return cnt; }
void rec(int pos,int *prod){
  if(pos==5){ // sigma6 = prod^{-1}
    int inv[6]; for(int i=0;i<m;i++) inv[prod[i]]=i;
    // check class
    int t=0; for(int i=0;i<m;i++){ if(inv[inv[i]]!=i) return; if(inv[i]>i) t++; } if(t!=K[5]) return;
    memcpy(cur[5],inv,sizeof(int)*6); if(!transitive()) return; N++; C+=cent(); return; }
  for(int a=0;a<ncls[K[pos]];a++){ int *s=cls[K[pos]][a]; memcpy(cur[pos],s,sizeof(int)*6); int np[6]; for(int i=0;i<m;i++) np[i]=prod[s[i]]; // prod o s
    rec(pos+1,np); }
}
int main(int argc,char**argv){ m=atoi(argv[1]); for(int i=0;i<6;i++) K[i]=atoi(argv[2+i]); gen(); int id[6]={0,1,2,3,4,5}; rec(0,id);
  long long f=1; for(int i=2;i<=m;i++) f*=i; printf("%lld %lld %lld\n",N,N/f,C/f); if(N%f) fprintf(stderr,"warn weighted not integer\n"); return 0; }
