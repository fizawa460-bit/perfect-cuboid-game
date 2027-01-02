// Independent Hurwitz class counts (audit): degree m<=6, 6 branch points, monodromy g_c = product of k_c disjoint
// transpositions, product 1, transitive. Prints: #tuples, weighted (#tuples/m!), classes (sum |centralizer| / m!).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int m; int cls[4][100][6]; int ncls[4];
static void gen(){ int a[6]; for(int k=0;k<4;k++) ncls[k]=0;
  int lim[6]; for(int i=0;i<6;i++) lim[i]=(i<m)?m:1;
  for(a[0]=0;a[0]<lim[0];a[0]++)for(a[1]=0;a[1]<lim[1];a[1]++)for(a[2]=0;a[2]<lim[2];a[2]++)
  for(a[3]=0;a[3]<lim[3];a[3]++)for(a[4]=0;a[4]<lim[4];a[4]++)for(a[5]=0;a[5]<lim[5];a[5]++){
    int used[6]={0},ok=1; for(int i=0;i<m;i++){ if(used[a[i]]){ok=0;break;} used[a[i]]=1; } if(!ok) continue;
    int t=0; for(int i=0;i<m;i++){ if(a[a[i]]!=i){ok=0;break;} if(a[i]>i) t++; } if(!ok||t>3) continue;
    memcpy(cls[t][ncls[t]++],a,sizeof(int)*6); } }
int K[6]; long long N=0,C=0,NI2=0,CI2=0,NI3=0,CI3=0; int cur[6][6];
static int blk(int bs){ // does the group preserve some partition of {0..5} into blocks of size bs? (m=6 only)
 int parts[20][6]; int np=0; if(bs==2){ int a[6]; for(int x=1;x<6;x++) for(int y=1;y<6;y++) for(int z=y+1;z<6;z++){ if(y==x||z==x) continue; int rest[2],r=0; for(int w=1;w<6;w++) if(w!=x&&w!=y&&w!=z) rest[r++]=w; if(y>rest[0]) continue; if(rest[0]>rest[1]) continue;
   a[0]=0;a[x]=0;a[y]=1;a[z]=1;a[rest[0]]=2;a[rest[1]]=2; (void)0; if(!(y<z)) continue; memcpy(parts[np++],a,sizeof a);} }
 else { for(int x=1;x<6;x++) for(int y=x+1;y<6;y++){ int a[6]; for(int w=0;w<6;w++) a[w]=1; a[0]=a[x]=a[y]=0; memcpy(parts[np++],a,sizeof a);} }
 for(int p=0;p<np;p++){ int ok=1; for(int j=0;j<6&&ok;j++) for(int u=0;u<6&&ok;u++) for(int v=0;v<6&&ok;v++) if(parts[p][u]==parts[p][v] && parts[p][cur[j][u]]!=parts[p][cur[j][v]]) ok=0; if(ok) return 1;} return 0; }
static int transitive(){ int seen[6]={0},st[36],sp=0,c=1; seen[0]=1; st[sp++]=0; while(sp){int x=st[--sp]; for(int j=0;j<6;j++){int y=cur[j][x]; if(!seen[y]){seen[y]=1;c++;st[sp++]=y;}}} return c==m; }
static int cent(){ int cnt=0; for(int t=0;t<m;t++){ int c[6]; for(int i=0;i<m;i++)c[i]=-1; c[0]=t; int st[64],sp=0,ok=1; st[sp++]=0;
  while(sp&&ok){ int x=st[--sp]; for(int j=0;j<6;j++){ int y=cur[j][x], cy=cur[j][c[x]]; if(c[y]<0){c[y]=cy;st[sp++]=y;} else if(c[y]!=cy){ok=0;break;} } }
  if(ok){ int used[6]={0}; for(int i=0;i<m;i++){ if(c[i]<0||used[c[i]]){ok=0;break;} used[c[i]]=1; } } if(ok) cnt++; } return cnt; }
static void rec(int pos,int *prod){
  if(pos==5){ int inv[6]; for(int i=0;i<m;i++) inv[prod[i]]=i;
    int t=0; for(int i=0;i<m;i++){ if(inv[inv[i]]!=i) return; if(inv[i]>i) t++; } if(t!=K[5]) return;
    memcpy(cur[5],inv,sizeof(int)*6); if(!transitive()) return; N++; int c=cent(); C+=c; if(m==6){ if(blk(2)){NI2++;CI2+=c;} if(blk(3)){NI3++;CI3+=c;} } return; }
  for(int a=0;a<ncls[K[pos]];a++){ int *s=cls[K[pos]][a]; memcpy(cur[pos],s,sizeof(int)*6); int np[6]; for(int i=0;i<m;i++) np[i]=prod[s[i]]; rec(pos+1,np); } }
int main(int argc,char**argv){ m=atoi(argv[1]); for(int i=0;i<6;i++) K[i]=atoi(argv[2+i]); gen(); int id[6]={0,1,2,3,4,5}; rec(0,id);
  long long f=1; for(int i=2;i<=m;i++) f*=i; if(N%f) fprintf(stderr,"warn weighted not integer\n"); if(C%f) fprintf(stderr,"warn classes not integer\n");
  printf("%lld %.6f %lld  blocks2: classes %lld  blocks3: classes %lld\n",N,(double)N/f,C/f,CI2/f,CI3/f); return 0; }
