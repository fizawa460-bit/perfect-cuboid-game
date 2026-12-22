#include <bits/stdc++.h>
using namespace std;
// usage: latc structfile S c1 c2 ... ; prints M(s,t) for s,t<=S (sum over structures, perms of rest labels)
int K,S; vector<int> cap; int ne; int eu[32],ev[32]; long long mult; long long T[256][256]; long long TG[800][64][64]; int gi=0;
int cur[16]; // index 0=a,1=b,2..=rest
void rec(int i){
  if(i==ne){ for(int k=0;k<K;k++) if(cur[2+k]!=cap[k]) return; T[cur[0]][cur[1]]+=mult; if(cur[0]<64&&cur[1]<64) TG[gi][cur[0]][cur[1]]+=mult; return;}
  int u=eu[i],v=ev[i];
  for(int y=1;;y++){
    cur[u]+=y; cur[v]+=y;
    bool ok=cur[0]<=S && cur[1]<=S;
    for(int k=0;k<K&&ok;k++) if(cur[2+k]>cap[k]) ok=false;
    if(!ok){cur[u]-=y;cur[v]-=y;break;}
    rec(i+1);
    cur[u]-=y; cur[v]-=y;
  }
}
int idx(char c){ if(c=='a')return 0; if(c=='b')return 1; return 2+(c-'0'); }
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); S=atoi(argv[2]); K=argc-3; vector<int> cs; for(int i=3;i<argc;i++)cs.push_back(2*atoi(argv[i]));
  memset(T,0,sizeof T);
  char line[4096];
  vector<int> perm(K); 
  while(fgets(line,sizeof line,f)){
    istringstream is(line); long long m; is>>m; string e; ne=0;
    vector<pair<int,int>> E;
    while(is>>e){ E.push_back({idx(e[0]),idx(e[1])}); }
    // order edges: put rest-rest edges first for pruning
    ne=E.size(); for(int i=0;i<ne;i++){eu[i]=E[i].first;ev[i]=E[i].second;}
    iota(perm.begin(),perm.end(),0);
    do{ cap.assign(K,0); for(int k=0;k<K;k++) cap[k]=cs[perm[k]]; mult=m; memset(cur,0,sizeof cur); rec(0);}while(next_permutation(perm.begin(),perm.end()));
    gi++;
  }
  for(int g=0;g<gi;g++) for(int s=0;s<=S&&s<64;s++)for(int t=0;t<=S&&t<64;t++) if(TG[g][s][t]) printf("%d %d %d %lld\n",g,s,t,TG[g][s][t]);
}
