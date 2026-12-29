# Copy of #1985 (05acf213) row2/scripts/np3/r2np3.py, unchanged, used by classify_n10.py / list_leaf.py.
# Row 2, n=p+3 with explicit trees and the label rule.
import itertools, sys
from collections import defaultdict
def sides(total):
    return {2:[[2],[1,1]],3:[[3],[2,1],[1,1,1]],1:[[1]]}[total]
def comps(j,sd): return [(j,'Z',0)]+[(j,'Y%d'%i,e) for i,e in enumerate(sd)]
def prufer_trees(N):
    if N==2: yield [(0,1)]; return
    for seq in itertools.product(range(N),repeat=N-2):
        deg=[1]*N
        for x in seq: deg[x]+=1
        edges=[]; d=deg[:]
        for x in seq:
            leaf=min(i for i in range(N) if d[i]==1)
            edges.append((leaf,x)); d[leaf]-=1; d[x]-=1
        u,v=[i for i in range(N) if d[i]==1]
        edges.append((u,v)); yield edges
_TC={}
def trees(m):
    if m in _TC:
        yield from _TC[m]; return
    res=list(_trees(m)); _TC[m]=res; yield from res
def _trees(m):
    # trees on m terminals + s Steiner nodes (deg>=3), up to relabel of Steiner
    seen=set()
    for s in range(0,max(0,m-2)+1):
        N=m+s
        for E in prufer_trees(N):
            adj=defaultdict(list)
            for a,b in E: adj[a].append(b); adj[b].append(a)
            if any(len(adj[i])<3 for i in range(m,N)): continue
            # canonical-ish key: for each terminal, sorted tuple of distances to other terminals
            key=tuple(sorted(E))
            if s>0:
                # dedupe Steiner relabelings by terminal distance matrix + degrees
                dist={}
                for t in range(m):
                    dd={t:0};q=[t]
                    while q:
                        x=q.pop()
                        for y in adj[x]:
                            if y not in dd: dd[y]=dd[x]+1;q.append(y)
                    dist[t]=tuple(dd[u] for u in range(m))
                key=('S',tuple(dist[t] for t in range(m)),tuple(len(adj[t]) for t in range(m)))
            if key in seen: continue
            seen.add(key); yield N,adj
def analyze(L1,L2,D1,D2,TOT,leafZ1,leafZ2,LP):
    out=defaultdict(list)
    for k in range(0,min(len(L1),len(L2))+1):
      for A in itertools.combinations(range(len(L1)),k):
        for B in itertools.permutations(range(len(L2)),k):
          pairs=list(zip(A,B))
          S=[('sh',L1[a],L2[b]) for a,b in pairs]+[('u1',c) for i,c in enumerate(L1) if i not in A]+[('u2',c) for i,c in enumerate(L2) if i not in B]
          m=len(S)
          if m<2: continue
          if k<=1 or m>5: continue  # s<=1 closed by crude counting (all p)
          for N,adj in trees(m):
            deg=[len(adj[i]) for i in range(m)]
            def mobtype(c): return c[1]=='Z' or c[2]==1
            def lp(i): return LP and S[i][0]=='sh' and mobtype(S[i][1]) and mobtype(S[i][2])
            d1=d2=0
            for i in range(m):
                if S[i][0]=='sh': continue
                c=S[i][1]
                h=0
                if mobtype(c):
                    for nb in adj[i]:
                        # S points reachable from i through nb with S-free interior
                        reach=[];stack=[(nb,i)]
                        while stack:
                            x,par=stack.pop()
                            if x<m: reach.append(x); continue
                            for y in adj[x]:
                                if y!=par: stack.append((y,x))
                        if any(lp(q) for q in reach): h+=1
                    if h>2: h=99  # three directions cannot all map into one label pair
                dfc=max(0,4-deg[i]+h)
                if S[i][0]=='u1': d1+=dfc
                else: d2+=dfc
            if d1>D1 or d2>D2 or d1+d2>TOT: v='count'
            else:
                v=None
                for i in range(m):
                    x=S[i]
                    if x[0]=='sh' and deg[i]==1 and ((x[1][1]=='Z')!=(x[2][1]=='Z')):
                        v='leafZ1' if x[1][1]=='Z' else 'leafZ2'; break
                if v is None:
                    v='open-MM' if any(x[0]=='sh' and x[1][1]=='Z' and x[2][1]=='Z' for x in S) else 'open'
            out[v].append((tuple(sd for sd in []),[(L1[a][1]+'='+L2[b][1]) for a,b in pairs],[(S[i][0],S[i][1][1] if S[i][0]!='sh' else S[i][1][1]+'/'+S[i][2][1],deg[i]) for i in range(m)],N-m))
    return out
if __name__=='__main__':
    tot=defaultdict(int); allopen=[]
    for s1 in sides(2):
      for s2 in sides(3):
        L1,L2=comps(1,s1),comps(2,s2)
        o=analyze(L1,L2,1,3,4,11,17,LP=True)
        for k,v in o.items():
            tot[k]+=len(v)
            if k in ('open','open-MM'): allopen+= [(tuple(s1),tuple(s2))+c[1:] for c in v]
    print(dict(tot))
    for c in allopen: print(c)
    mm=[c for c in allopen if any(x[1]=='Z/Z' for x in c[3])]
    d1=[c for c in mm if [x for x in c[3] if x[1]=='Z/Z'][0][2]==1]
    print('MM total',len(mm),'deg(zeta)=1:',len(d1),'deg(zeta)>=2:',len(mm)-len(d1))
