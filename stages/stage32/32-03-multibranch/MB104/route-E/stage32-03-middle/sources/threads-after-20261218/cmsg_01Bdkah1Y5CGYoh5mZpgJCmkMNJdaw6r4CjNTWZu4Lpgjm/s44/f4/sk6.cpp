// enumerate skeleton structures for t 4-valent vertices + 2 leaves, planar, connected, leaves in different faces
#include <bits/stdc++.h>
using namespace std;
int t,H,L1,L2; int alpha_[64], sigma_[64], vert_[64];
unordered_map<string,long long> cnt; long long total=0;
int par[32]; int fnd(int x){while(par[x]!=x)x=par[x]=par[par[x]];return x;}
void evaluate(){
  int V=t+2; for(int i=0;i<V;i++)par[i]=i;
  for(int h=0;h<H;h++){int a=fnd(vert_[h]),b=fnd(vert_[alpha_[h]]); if(a!=b)par[a]=b;}
  int r=fnd(0); for(int i=1;i<V;i++) if(fnd(i)!=r) return;
  int seen[64]; for(int h=0;h<H;h++)seen[h]=-1; int nf=0;
  for(int h=0;h<H;h++) if(seen[h]<0){int x=h; while(seen[x]<0){seen[x]=nf; x=sigma_[alpha_[x]];} nf++;}
  if(V-H/2+nf!=2) return;
  int a=seen[L1],b=seen[L2]; if(a==b) return;
  // label: a->'a', b->'b', rest by first appearance
  char lab[64]; for(int i=0;i<nf;i++)lab[i]=0; lab[a]='a'; lab[b]='b'; char nx='0';
  for(int h=0;h<H;h++){int f=seen[h]; if(!lab[f]) lab[f]=nx++;}
  vector<string> ed;
  for(int h=0;h<H;h++){int g=alpha_[h]; if(h<g && h!=L1&&h!=L2&&g!=L1&&g!=L2){char x=lab[seen[h]],y=lab[seen[g]]; if(x>y)swap(x,y); ed.push_back(string()+x+y);} }
  sort(ed.begin(),ed.end()); string k; for(auto&e:ed){k+=e;k+=' ';}
  cnt[k]++; total++;
}
int used[64];
void rec(){
  int h=0; while(h<H && used[h]) h++;
  if(h==H){evaluate();return;}
  used[h]=1;
  for(int g=h+1;g<H;g++) if(!used[g]){
    if(h==L2 && g==L1) continue;
    used[g]=1; alpha_[h]=g; alpha_[g]=h; rec(); used[g]=0;
  }
  used[h]=0;
}
int main(int argc,char**argv){
  t=atoi(argv[1]); H=4*t+2; L1=4*t; L2=4*t+1;
  for(int v=0;v<t;v++)for(int i=0;i<4;i++){int h=4*v+i; sigma_[h]=4*v+(i+1)%4; vert_[h]=v;}
  sigma_[L1]=L1; sigma_[L2]=L2; vert_[L1]=t; vert_[L2]=t+1;
  memset(used,0,sizeof used);
  // fix L1 paired with half-edge 0 (multiply by 4t)
  used[L1]=used[0]=1; alpha_[L1]=0; alpha_[0]=L1;
  rec();
  fprintf(stderr,"valid %lld keys %zu\n",total,cnt.size());
  for(auto&p:cnt) printf("%lld %s\n",p.second*4*t,p.first.c_str());
}
