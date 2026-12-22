// Nielsen enumeration for type 022233, angular order O=[3,0,5,2,1,4]
// angular prof digits [2,0,3,2,2,3]: cycle types 22111, id, 2221, 22111, 22111, 2221
// product h5 h4 h3 h2 h1 h0 = 1. Fix h0=(01)(23); canonical = min over
// centralizer of h0 (48 conjugations). Pure-braid orbits via A_ij words.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef struct { uint8_t p[7]; } Perm;
Perm dbl2[105]; int nd2=0;
Perm inv222[105]; int ninv=0;
Perm cent[5040]; int ncent=0;
Perm compose(Perm a, Perm b){ Perm r; for(int i=0;i<7;i++) r.p[i]=a.p[b.p[i]]; return r; }
Perm inverse(Perm a){ Perm r; for(int i=0;i<7;i++) r.p[a.p[i]]=i; return r; }
int cyc_count(Perm a,int len){ int seen[7]={0},c=0;
  for(int i=0;i<7;i++) if(!seen[i]){int j=i,l=0;while(!seen[j]){seen[j]=1;j=a.p[j];l++;} if(l==len)c++;}
  return c; }
int transitive(Perm g[6]){ int seen[7]={0},stack[7],sp=0; seen[0]=1;stack[sp++]=0;
  while(sp){int x=stack[--sp]; for(int k=0;k<6;k++){int y=g[k].p[x]; if(!seen[y]){seen[y]=1;stack[sp++]=y;}}}
  for(int i=0;i<7;i++) if(!seen[i]) return 0; return 1; }
unsigned __int128 encode_tuple(Perm g[6]){ unsigned __int128 e=0;
  for(int k=0;k<6;k++) for(int i=0;i<7;i++) e=(e<<3)|g[k].p[i]; return e; }
unsigned __int128 canonical(Perm g[6], Perm out[6]){
  unsigned __int128 best=~(unsigned __int128)0;
  for(int t=0;t<ncent;t++){ Perm s=cent[t], si=inverse(s); Perm h[6];
    for(int k=0;k<6;k++) h[k]=compose(compose(s,g[k]),si);
    unsigned __int128 e=encode_tuple(h);
    if(e<best){best=e; if(out) memcpy(out,h,sizeof(h));} }
  return best; }
#define HSIZE 16384
typedef struct Node{ unsigned __int128 key; int idx; struct Node* next; } Node;
Node* table[HSIZE];
int lookup(unsigned __int128 key){ unsigned h=(unsigned)(key^(key>>64))&(HSIZE-1);
  for(Node*n=table[h];n;n=n->next) if(n->key==key) return n->idx; return -1; }
void insert(unsigned __int128 key,int idx){ unsigned h=(unsigned)(key^(key>>64))&(HSIZE-1);
  Node*n=malloc(sizeof(Node)); n->key=key;n->idx=idx;n->next=table[h];table[h]=n; }
Perm reps[100000][6]; int nrep=0;
void sigma_act(Perm g[6],int i,int invflag){ Perm a=g[i],b=g[i+1];
  if(!invflag){ g[i]=b; g[i+1]=compose(compose(b,a),inverse(b)); }
  else { g[i]=compose(compose(inverse(a),b),a); g[i+1]=a; } }
int apply_word(Perm g0[6], int word[][2], int len){ Perm g[6]; memcpy(g,g0,sizeof(g));
  for(int t=0;t<len;t++) sigma_act(g,word[t][0],word[t][1]);
  // canonical() assumes g[0] is conjugate to fixed h0 form via centralizer only;
  // for braid images g[0] may differ: first conjugate g[0] to (01)(23).
  // find s with s g0 s^-1 = h0fix: map pairs of g0 to (0,1),(2,3), fixed pts to 4,5,6
  Perm h0fix; {int v[7]={1,0,3,2,4,5,6}; for(int i=0;i<7;i++)h0fix.p[i]=v[i];}
  int pairs[2][2],np=0,fixed[3],nf=0,seen[7]={0};
  for(int i=0;i<7;i++) if(!seen[i]){ if(g[0].p[i]==i){fixed[nf++]=i;seen[i]=1;}
    else {pairs[np][0]=i;pairs[np][1]=g[0].p[i];np++;seen[i]=seen[g[0].p[i]]=1;} }
  Perm s; s.p[pairs[0][0]]=0;s.p[pairs[0][1]]=1;s.p[pairs[1][0]]=2;s.p[pairs[1][1]]=3;
  for(int i=0;i<3;i++) s.p[fixed[i]]=4+i;
  Perm si=inverse(s); Perm h[6];
  for(int k=0;k<6;k++) h[k]=compose(compose(s,g[k]),si);
  Perm out[6]; unsigned __int128 e=canonical(h,out); return lookup(e); }
int main(){
  // generate all perms, classify
  int idx[7]={0,1,2,3,4,5,6};
  Perm h0fix; {int v[7]={1,0,3,2,4,5,6}; for(int i=0;i<7;i++)h0fix.p[i]=v[i];}
  while(1){ Perm p; for(int i=0;i<7;i++)p.p[i]=idx[i];
    if(cyc_count(p,2)==2&&cyc_count(p,1)==3) dbl2[nd2++]=p;
    if(cyc_count(p,2)==3&&cyc_count(p,1)==1) inv222[ninv++]=p;
    Perm c=compose(compose(p,h0fix),inverse(p));
    if(memcmp(&c,&h0fix,sizeof(Perm))==0) cent[ncent++]=p;
    int i=5; while(i>=0&&idx[i]>idx[i+1])i--; if(i<0)break;
    int j=6; while(idx[j]<idx[i])j--; int t=idx[i];idx[i]=idx[j];idx[j]=t;
    for(int l=i+1,r=6;l<r;l++,r--){t=idx[l];idx[l]=idx[r];idx[r]=t;} }
  printf("dbl2 %d inv222 %d centralizer %d\n",nd2,ninv,ncent);
  Perm ident; for(int i=0;i<7;i++)ident.p[i]=i;
  long raw=0,rawtrans=0;
  for(int a=0;a<ninv;a++) for(int b=0;b<nd2;b++) for(int c2=0;c2<nd2;c2++){
    Perm g[6]; g[0]=h0fix; g[1]=ident; g[2]=inv222[a]; g[3]=dbl2[b]; g[4]=dbl2[c2];
    Perm prod=g[0]; for(int k=1;k<5;k++) prod=compose(g[k],prod);
    g[5]=inverse(prod);
    if(!(cyc_count(g[5],2)==3&&cyc_count(g[5],1)==1)) continue;
    raw++;
    if(!transitive(g)) continue;
    rawtrans++;
    Perm out[6]; unsigned __int128 e=canonical(g,out);
    if(lookup(e)<0){ insert(e,nrep); memcpy(reps[nrep],out,sizeof(out)); nrep++; }
  }
  printf("raw(h0 fixed) %ld transitive %ld canonical classes %d\n",raw,rawtrans,nrep);
  // sort reps by encoding for stable output: simple insertion via qsort on encoded
  // (keep index mapping consistent: rebuild hash after sort)
  // encode array
  static unsigned __int128 enc[100000];
  for(int i=0;i<nrep;i++) enc[i]=encode_tuple(reps[i]);
  for(int i=0;i<nrep;i++) for(int j=i+1;j<nrep;j++) if(enc[j]<enc[i]){
    unsigned __int128 te=enc[i];enc[i]=enc[j];enc[j]=te;
    Perm tmp[6]; memcpy(tmp,reps[i],sizeof(tmp)); memcpy(reps[i],reps[j],sizeof(tmp)); memcpy(reps[j],tmp,sizeof(tmp)); }
  memset(table,0,sizeof(table));
  for(int i=0;i<nrep;i++) insert(enc[i],i);
  FILE*f=fopen("nielsen022233_reps.txt","w");
  for(int i=0;i<nrep;i++){ for(int k=0;k<6;k++){ for(int j=0;j<7;j++) fprintf(f,"%d",reps[i][k].p[j]); fprintf(f,k<5?" ":"\n"); } }
  fclose(f);
  // pure braid orbits
  int seen[100000]={0}; int orbits=0;
  printf("pure braid orbits:");
  for(int s=0;s<nrep;s++) if(!seen[s]){
    static int stack[100000]; int sp=0,size=0; seen[s]=1;stack[sp++]=s;
    while(sp){ int cur=stack[--sp]; size++;
      for(int i=0;i<6;i++) for(int j=i+1;j<6;j++){
        int word[32][2]; int len=0;
        for(int t=i+1;t<=j-1;t++){word[len][0]=t;word[len][1]=1;len++;}
        word[len][0]=i;word[len][1]=0;len++;
        word[len][0]=i;word[len][1]=0;len++;
        for(int t=j-1;t>=i+1;t--){word[len][0]=t;word[len][1]=0;len++;}
        int nb=apply_word(reps[cur],word,len);
        if(nb>=0&&!seen[nb]){seen[nb]=1;stack[sp++]=nb;}
      } }
    orbits++; printf(" %d",size);
  }
  printf(" (%d orbits)\n",orbits);
  return 0;
}
