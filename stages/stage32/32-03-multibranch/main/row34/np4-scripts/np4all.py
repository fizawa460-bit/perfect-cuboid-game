# W-W configurations at n=p+r for rows 2,34,6 with explicit hull trees and rules:
#  deficits (4-deg) + label rule h (directions toward a label-preserving shared point),
#  Moebius-type unshared: h>=3 impossible; leaf lemma (main on side, leaf); Lemma A (main on side of degree e: e<=3 rows2/6, e<=4 rows34).
import itertools, sys
from collections import defaultdict
exec(open('r2np3b.py').read().split("def analyze")[0])
_g={}; exec(open('semitrees.py').read().split("if __name__")[0],_g); grow=_g['grow']
_SC={}
def trees(m):
    if m not in _SC: _SC[m]=grow(m)
    return _SC[m]
def sides(total):
    return {1:[[1]],2:[[2],[1,1]],3:[[3],[2,1],[1,1,1]],4:[[4],[3,1],[2,2],[2,1,1],[1,1,1,1]]}[total]
def analyze(L1,L2,D1,D2,TOT,row):
    out=defaultdict(list); global CNT
    emax=4 if row=='row34' else 3
    for k in range(2,min(len(L1),len(L2))+1):
      for A in itertools.combinations(range(len(L1)),k):
        for B in itertools.permutations(range(len(L2)),k):
          pairs=list(zip(A,B))
          bad=False
          for a,b in pairs:
            c1,c2=L1[a],L2[b]
            if c1[1]=='Z' and c2[1]!='Z' and c2[2]>emax: bad=True
            if c2[1]=='Z' and c1[1]!='Z' and c1[2]>emax: bad=True
          S=[('sh',L1[a],L2[b]) for a,b in pairs]+[('u1',c) for i,c in enumerate(L1) if i not in A]+[('u2',c) for i,c in enumerate(L2) if i not in B]
          m=len(S)
          if m>6: continue  # m>=7 impossible: u<=(s+2)/2 and s<=5
          for N,adj in trees(m):
            deg=[len(adj[i]) for i in range(m)]
            if bad: CNT['lemmaA']+=1; continue
            def mob(c): return c[1]=='Z' or c[2]==1
            def lp(i):
                if S[i][0]!='sh' or not(mob(S[i][1]) and mob(S[i][2])): return False
                if row!='row34' or deg[i]<=2: return True
                # widened Lemma V (tool 2): Z/Z with deg 3, count dirty directions not reaching a base-LP point
                if S[i][1][1]=='Z' and S[i][2][1]=='Z' and deg[i]==3:
                    bad_dirs=0
                    for nb in adj[i]:
                        reach=[];stack=[(nb,i)]
                        while stack:
                            x,par=stack.pop()
                            if x<m: reach.append(x); continue
                            for y in adj[x]:
                                if y!=par: stack.append((y,x))
                        # first S point reached along each branch with no S in between = reach list (S points adjacent via Steiner)
                        if not any(S[q][0]=='sh' and mob(S[q][1]) and mob(S[q][2]) and deg[q]<=2 for q in reach): bad_dirs+=1
                    return bad_dirs<=2
                return False
            d1=d2=0; imp=False
            for i in range(m):
                if S[i][0]=='sh': continue
                c=S[i][1]; h=0
                for nb in adj[i]:
                    reach=[];stack=[(nb,i)]
                    while stack:
                        x,par=stack.pop()
                        if x<m: reach.append(x); continue
                        for y in adj[x]:
                            if y!=par: stack.append((y,x))
                    if any(lp(q) for q in reach): h+=1
                if mob(c) and h>2: imp=True
                h=min(h,2)
                dfc=max(0,4-deg[i]+h)
                if S[i][0]=='u1': d1+=dfc
                else: d2+=dfc
            if imp or d1>D1 or d2>D2 or d1+d2>TOT: v='count'
            else:
                v=None
                for i in range(m):
                    x=S[i]
                    if x[0]=='sh' and deg[i]==1 and ((x[1][1]=='Z')!=(x[2][1]=='Z')):
                        v='leaf'; break
                if v is None:
                    v='open-MM' if any(x[0]=='sh' and x[1][1]=='Z' and x[2][1]=='Z' for x in S) else 'open'
            CNT[v]+=1
            if v in ('open','open-MM'): out[v].append((sorted((i,j) for i in range(N) for j in adj[i] if i<j),[(L1[a][1]+'='+L2[b][1]) for a,b in pairs],[(S[i][0],S[i][1][1] if S[i][0]!='sh' else S[i][1][1]+'/'+S[i][2][1],S[i][1][2] if S[i][0]!='sh' else (S[i][1][2],S[i][2][2]),deg[i]) for i in range(m)],N-m))
    return out
row=sys.argv[1]; r=int(sys.argv[2])
if row=='row2': s1s,s2s,D1,D2=sides(r-1),sides(r),1,3
elif row=='row6': s1s,s2s,D1,D2=sides(r),sides(r),2,2
else: s1s,s2s,D1,D2=sides(r),sides(r),3,3
tot=defaultdict(int); allopen=[]; CNT=defaultdict(int)
for s1 in s1s:
  for s2 in s2s:
    o=analyze(comps(1,s1),comps(2,s2),D1,D2,4,row)
    for k,v in o.items():
        if k in ('open','open-MM'): allopen+=[(tuple(s1),tuple(s2))+tuple(c) for c in v]
print(dict(CNT))
for c in allopen: print(c)
mm=[c for c in allopen if any(x[1]=='Z/Z' for x in c[4])]
d1=[c for c in mm if [x for x in c[4] if x[1]=='Z/Z'][0][3]==1]
print('MM total',len(mm),'deg(zeta)=1:',len(d1),'deg(zeta)>=2:',len(mm)-len(d1))
