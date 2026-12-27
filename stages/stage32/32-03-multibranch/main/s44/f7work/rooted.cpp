// rooted enumeration of planar 4-valent maps with t vertices + 2 leaves (L1 root, L2), vertices in BFS discovery order.
// each rooted map appears exactly once. output: key (face-labelled edge multiset) and count of rooted maps.
#include <bits/stdc++.h>
using namespace std;
int t,H; // half-edges: vertex v has 4v..4v+3 (rotation i->i+1), L1 = 4t, L2 = 4t+1
int alpha_[64], sigma_[64], vert_[64]; int nv; bool usedL2;
unordered_map<string,long long> cnt; long long total=0, leaves_=0;
void evaluate(){
  int seen[64]; for(int h=0;h<H;h++)seen[h]=-1; int nf=0;
  for(int h=0;h<H;h++) if(seen[h]<0){int x=h; while(seen[x]<0){seen[x]=nf; x=sigma_[alpha_[x]];} nf++;}
  int V=t+2; if(V-H/2+nf!=2) return;
  int L1=4*t,L2=4*t+1; int a=seen[L1],b=seen[L2]; if(a==b) return;
  total++;
  // distribute over labelings: vertex 0 fixed (L1 at its slot 0), others: order and rotation offset
  int other=nf-2; static long long fact[16]={1}; for(int i=1;i<16;i++)fact[i]=fact[i-1]*i;
  vector<int> order; vector<char> isin(nf,0); isin[a]=isin[b]=1; // a,b pre-labelled
  vector<int> usedv(t,0); map<vector<int>,long long> acc;
  function<void(int,vector<int>&,vector<char>&,long long)> dfs=[&](int pos, vector<int>& ord, vector<char>& in, long long mult){
    if((int)ord.size()==other || pos==t){
      int rem=t-pos; long long w=mult*fact[rem]; for(int i=0;i<rem;i++) w*=4;
      acc[ord]+=w; return; }
    for(int u=0;u<t;u++) if(!usedv[u] && (pos>0 || u==0)){
      usedv[u]=1;
      int r0 = (pos==0)?0:0, r1=(pos==0)?1:4;
      for(int r=r0;r<r1;r++){
        int sz=ord.size(); vector<int> added;
        for(int i=0;i<4;i++){int f=seen[4*u+(i+r)%4]; if(!in[f]){in[f]=1; ord.push_back(f); added.push_back(f);} }
        dfs(pos+1,ord,in,mult);
        for(int f:added) in[f]=0; ord.resize(sz);
      }
      usedv[u]=0;
    }
  };
  dfs(0,order,isin,1);
  for(auto&pr:acc){ auto&ord=pr.first;
      char lab[64]; for(int i=0;i<nf;i++)lab[i]=0; lab[a]='a'; lab[b]='b';
      for(int i=0;i<(int)ord.size();i++) lab[ord[i]]='0'+i;
      vector<string> ed;
      for(int h=0;h<H;h++){int g=alpha_[h]; if(h<g && h!=L1&&h!=L2&&g!=L1&&g!=L2){char x=lab[seen[h]],y=lab[seen[g]]; if(x>y)swap(x,y); ed.push_back(string()+x+y);} }
      sort(ed.begin(),ed.end()); string k; for(auto&e:ed){k+=e;k+=' ';}
      cnt[k]+=pr.second; }
}
bool paired[64];
void rec(int h){ // h: next half-edge to process, in index order among discovered vertices (vertex indices are BFS order)
  while(h<4*nv && paired[h]) h++;
  if(h>=4*nv){ if(nv==t && usedL2) evaluate(); return; }
  paired[h]=1;
  // partner: unpaired half-edge of a discovered vertex
  for(int g=h+1; g<4*nv; g++) if(!paired[g]){ paired[g]=1; alpha_[h]=g; alpha_[g]=h; rec(h+1); paired[g]=0; }
  // partner: new vertex, entering at its half-edge 0
  if(nv<t){ int g=4*nv; nv++; paired[g]=1; alpha_[h]=g; alpha_[g]=h; rec(h+1); paired[g]=0; nv--; }
  // partner: leaf L2
  if(!usedL2){ int g=4*t+1; usedL2=1; alpha_[h]=g; alpha_[g]=h; rec(h+1); usedL2=0; }
  paired[h]=0;
}
int main(int argc,char**argv){
  t=atoi(argv[1]); H=4*t+2;
  for(int v=0;v<t;v++)for(int i=0;i<4;i++){int h=4*v+i; sigma_[h]=4*v+(i+1)%4; vert_[h]=v;}
  int L1=4*t,L2=4*t+1; sigma_[L1]=L1; sigma_[L2]=L2;
  memset(paired,0,sizeof paired); nv=1; usedL2=false;
  alpha_[L1]=0; alpha_[0]=L1; paired[0]=1;
  rec(1);
  fprintf(stderr,"rooted planar maps %lld keys %zu\n",total,cnt.size());
  for(auto&p:cnt) printf("%lld %s\n",p.second,p.first.c_str());
}
