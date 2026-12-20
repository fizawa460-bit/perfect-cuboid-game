#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
// Nielsen tuples in angular order O=[3,0,5,2,1,4], classes 222,T,222,T,T,222,
// product h5*h4*h3*h2*h1*h0=1. Canonical: min over conj sending h1 to (01).
typedef struct { uint8_t p[7]; } Perm;
Perm transp[21]; int ntrans=0;
Perm inv222[105]; int ninv=0;
Perm compose(Perm a, Perm b){ Perm r; for(int i=0;i<7;i++) r.p[i]=a.p[b.p[i]]; return r; }
Perm inverse(Perm a){ Perm r; for(int i=0;i<7;i++) r.p[a.p[i]]=i; return r; }
int cycle_type222(Perm a){
  int seen[7]={0}, fixed=0, two=0;
  for(int i=0;i<7;i++) if(!seen[i]){
    int j=i,len=0; while(!seen[j]){seen[j]=1;j=a.p[j];len++;}
    if(len==1)fixed++; else if(len==2)two++; else return 0;
  }
  return fixed==1 && two==3;
}
int transitive(Perm g[6]){
  int seen[7]={0}; int stack[7],sp=0; seen[0]=1; stack[sp++]=0;
  while(sp){int x=stack[--sp]; for(int k=0;k<6;k++){int y=g[k].p[x]; if(!seen[y]){seen[y]=1;stack[sp++]=y;}}}
  for(int i=0;i<7;i++) if(!seen[i]) return 0;
  return 1;
}
unsigned __int128 encode_tuple(Perm g[6]){
  unsigned __int128 e=0;
  for(int k=0;k<6;k++) for(int i=0;i<7;i++) e=(e<<3)|g[k].p[i];
  return e;
}
unsigned __int128 canonical(Perm g[6], Perm out[6]){
  int a=-1,b=-1;
  for(int i=0;i<7;i++) if(g[1].p[i]!=i){ if(a<0)a=i; else b=i; }
  int rest[5],nr=0;
  for(int i=0;i<7;i++) if(i!=a&&i!=b) rest[nr++]=i;
  unsigned __int128 best=~(unsigned __int128)0;
  for(int swap=0;swap<2;swap++){
    int pp[5]={2,3,4,5,6};
    while(1){
      Perm s; s.p[a]=swap?1:0; s.p[b]=swap?0:1;
      for(int i=0;i<5;i++) s.p[rest[i]]=pp[i];
      Perm si=inverse(s); Perm h[6];
      for(int k=0;k<6;k++) h[k]=compose(compose(s,g[k]),si);
      unsigned __int128 e=encode_tuple(h);
      if(e<best){best=e; if(out) memcpy(out,h,sizeof(h));}
      int i=3; while(i>=0 && pp[i]>pp[i+1]) i--;
      if(i<0) break;
      int j=4; while(pp[j]<pp[i]) j--;
      int t=pp[i];pp[i]=pp[j];pp[j]=t;
      for(int l=i+1,r=4;l<r;l++,r--){t=pp[l];pp[l]=pp[r];pp[r]=t;}
    }
  }
  return best;
}
#define HSIZE 8192
typedef struct Node{ unsigned __int128 key; int idx; struct Node* next; } Node;
Node* table[HSIZE];
int lookup(unsigned __int128 key){
  unsigned h=(unsigned)(key ^ (key>>64)) & (HSIZE-1);
  for(Node*n=table[h];n;n=n->next) if(n->key==key) return n->idx;
  return -1;
}
void insert(unsigned __int128 key,int idx){
  unsigned h=(unsigned)(key ^ (key>>64)) & (HSIZE-1);
  Node*n=malloc(sizeof(Node)); n->key=key;n->idx=idx;n->next=table[h];table[h]=n;
}
Perm reps[100000][6]; int nrep=0;
void sigma_act(Perm g[6],int i,int invflag){
  Perm a=g[i],b=g[i+1];
  if(!invflag){ g[i]=b; g[i+1]=compose(compose(b,a),inverse(b)); }
  else { g[i]=compose(compose(inverse(a),b),a); g[i+1]=a; }
}
int apply_word(Perm g0[6], int word[][2], int len){
  Perm g[6]; memcpy(g,g0,sizeof(g));
  for(int t=0;t<len;t++) sigma_act(g,word[t][0],word[t][1]);
  Perm out[6]; unsigned __int128 e=canonical(g,out);
  return lookup(e);
}
int Aword(int i,int j,int word[][2]){
  int len=0;
  for(int t=i+1;t<=j-1;t++){word[len][0]=t;word[len][1]=1;len++;}
  word[len][0]=i;word[len][1]=0;len++;
  word[len][0]=i;word[len][1]=0;len++;
  for(int t=j-1;t>=i+1;t--){word[len][0]=t;word[len][1]=0;len++;}
  return len;
}
int main(){
  for(int i=0;i<7;i++) for(int j=i+1;j<7;j++){
    Perm p; for(int k=0;k<7;k++)p.p[k]=k; p.p[i]=j;p.p[j]=i; transp[ntrans++]=p;
  }
  {
    int stack_rest[64][6]; int stack_n[64]; int stack_pairs[64][3][2]; int stack_np[64]; int sp=0;
    for(int f=0;f<7;f++){
      int rest[6],nr=0; for(int i=0;i<7;i++) if(i!=f)rest[nr++]=i;
      memcpy(stack_rest[sp],rest,sizeof(rest)); stack_n[sp]=6; stack_np[sp]=0; sp++;
      while(sp){
        sp--; int n=stack_n[sp]; int np=stack_np[sp];
        int cur[6]; memcpy(cur,stack_rest[sp],sizeof(cur));
        int pairs[3][2]; memcpy(pairs,stack_pairs[sp],sizeof(pairs));
        if(n==0){
          Perm p; for(int k=0;k<7;k++)p.p[k]=k;
          for(int t=0;t<3;t++){p.p[pairs[t][0]]=pairs[t][1];p.p[pairs[t][1]]=pairs[t][0];}
          inv222[ninv++]=p; continue;
        }
        for(int i=1;i<n;i++){
          int rem[6],nr2=0;
          for(int j=1;j<n;j++) if(j!=i) rem[nr2++]=cur[j];
          memcpy(stack_rest[sp],rem,sizeof(rem)); stack_n[sp]=nr2;
          memcpy(stack_pairs[sp],pairs,sizeof(pairs));
          stack_pairs[sp][np][0]=cur[0]; stack_pairs[sp][np][1]=cur[i];
          stack_np[sp]=np+1; sp++;
        }
      }
    }
  }
  Perm h1; for(int k=0;k<7;k++)h1.p[k]=k; h1.p[0]=1;h1.p[1]=0;
  long raw=0, rawtrans=0;
  for(int a=0;a<ninv;a++) for(int b=0;b<ninv;b++)
   for(int c=0;c<ntrans;c++) for(int d=0;d<ntrans;d++){
    Perm g[6]; g[0]=inv222[a]; g[1]=h1; g[2]=inv222[b]; g[3]=transp[c]; g[4]=transp[d];
    Perm prod=g[0];
    for(int k=1;k<5;k++) prod=compose(g[k],prod); // g4..g0
    g[5]=inverse(prod);
    if(!cycle_type222(g[5])) continue;
    raw++;
    if(!transitive(g)) continue;
    rawtrans++;
    Perm out[6]; unsigned __int128 e=canonical(g,out);
    if(lookup(e)<0){ insert(e,nrep); memcpy(reps[nrep],out,sizeof(out)); nrep++; }
  }
  printf("trans %d inv222 %d raw(h1 fixed) %ld transitive %ld canonical orbits %d\n",ntrans,ninv,raw,rawtrans,nrep);
  // known tuples
  int known[100000]={0}; int nknown=0, known_distinct=0;
  FILE*f=fopen("known_angular_tuples.txt","r");
  if(!f){perror("known"); return 1;}
  char line[256];
  while(fgets(line,sizeof(line),f)){
    Perm g[6]; char *p=line;
    for(int k=0;k<6;k++){ for(int i=0;i<7;i++) g[k].p[i]=*p++-'0'; p++; }
    Perm out[6]; unsigned __int128 e=canonical(g,out);
    int idx=lookup(e);
    if(idx<0){ printf("known tuple not in reps!\n"); return 1; }
    if(!known[idx]){known[idx]=1; known_distinct++;}
    nknown++;
  }
  fclose(f);
  printf("known tuples %d distinct classes %d missing %d\n",nknown,known_distinct,nrep-known_distinct);
  FILE*fr=fopen("nielsen_angular_reps.txt","w");
  FILE*fm=fopen("nielsen_angular_missing24.txt","w");
  for(int s=0;s<nrep;s++){
    for(int k=0;k<6;k++){for(int i=0;i<7;i++)fprintf(fr,"%d",reps[s][k].p[i]); if(k<5)fprintf(fr," ");}
    fprintf(fr,"\n");
    if(!known[s]){
      printf(" MISSING %d:",s);
      for(int k=0;k<6;k++){printf(" ");for(int i=0;i<7;i++)printf("%d",reps[s][k].p[i]);}
      printf("\n");
      for(int k=0;k<6;k++){for(int i=0;i<7;i++)fprintf(fm,"%d",reps[s][k].p[i]); if(k<5)fprintf(fm," ");}
      fprintf(fm,"\n");
    }
  }
  fclose(fr); fclose(fm);
  int O[6]={3,0,5,2,1,4};
  for(int i=0;i<6;i++) for(int j=i+1;j<6;j++){
    int word[32][2]; int len=Aword(i,j,word);
    int km=0, kk=0;
    for(int s=0;s<nrep;s++) if(known[s]){
      int nb=apply_word(reps[s],word,len);
      if(known[nb]) kk++; else km++;
    }
    printf("A%d%d (B %d around %d): known->missing %d known->known %d\n",i,j,O[i],O[j],km,kk);
  }
  // pure braid orbits
  {
    int seen[100000]={0}; int orbits=0;
    printf("pure braid orbits:");
    for(int s=0;s<nrep;s++) if(!seen[s]){
      int stack[100000],sp=0,size=0; seen[s]=1;stack[sp++]=s;
      while(sp){
        int cur=stack[--sp]; size++;
        for(int i=0;i<6;i++) for(int j=i+1;j<6;j++){
          int word[32][2]; int len=Aword(i,j,word);
          int nb=apply_word(reps[cur],word,len);
          if(nb>=0 && !seen[nb]){seen[nb]=1;stack[sp++]=nb;}
        }
      }
      orbits++; printf(" %d",size);
    }
    printf(" (%d orbits)\n",orbits);
  }
  return 0;
}
