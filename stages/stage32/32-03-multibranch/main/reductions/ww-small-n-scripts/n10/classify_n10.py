# Row 2, n=10 (p=7): classify the leafZ1 / leafZ2 / deg(zeta)=2 configurations of r2np3.py (#1985) by the p=7 rules of
# WW-SMALL-N-20261229.md §4.
#  E3 : Z1 sits on a leg-2 side of degree 3                         -> leg-2 deficit >= 4 at Z1          (closed)
#  E2U: Z1 sits on a leg-2 side of degree 2, plus the crude deficit d2 of leg-2-only Mobius-type points (r2np3 rule)
#       -> leg-2 deficit >= 2 + d2 > 3                                                                  (closed)
#  R1 : Z1 is a leaf whose tree neighbour X is an S point in P∩Q other than Z2 (no Steiner point in between)
#       -> leg-1 has >= 6 simple c-points in the room Z1-X, leg 2 has <= e + deg2(X) <= 3 points there  (closed)
import itertools, importlib.util as u
from collections import defaultdict
s=u.spec_from_file_location('r','r2np3.py'); r=u.module_from_spec(s); s.loader.exec_module(r)
def mob(c): return c[1]=='Z' or c[2]==1
res=defaultdict(list)
for s1 in r.sides(2):
  for s2 in r.sides(3):
    L1,L2=r.comps(1,s1),r.comps(2,s2)
    for k in range(0,min(len(L1),len(L2))+1):
      for A in itertools.combinations(range(len(L1)),k):
        for B in itertools.permutations(range(len(L2)),k):
          pairs=list(zip(A,B))
          S=[('sh',L1[a],L2[b]) for a,b in pairs]+[('u1',c) for i,c in enumerate(L1) if i not in A]+[('u2',c) for i,c in enumerate(L2) if i not in B]
          m=len(S)
          if m<2 or k<=1 or m>5: continue
          for N,adj in r.trees(m):
            deg=[len(adj[i]) for i in range(m)]
            def lp(i): return S[i][0]=='sh' and mob(S[i][1]) and mob(S[i][2])
            d1=d2=0
            for i in range(m):
                if S[i][0]=='sh': continue
                c=S[i][1]; h=0
                if mob(c):
                    for nb in adj[i]:
                        reach=[];stack=[(nb,i)]
                        while stack:
                            x,par=stack.pop()
                            if x<m: reach.append(x); continue
                            for y in adj[x]:
                                if y!=par: stack.append((y,x))
                        if any(lp(q) for q in reach): h+=1
                    if h>2: h=99
                dfc=max(0,4-deg[i]+h)
                if S[i][0]=='u1': d1+=dfc
                else: d2+=dfc
            if d1>1 or d2>3 or d1+d2>4: continue   # closed by r2np3's count (p>=7)
            kind=None
            for i in range(m):
                x=S[i]
                if x[0]=='sh' and deg[i]==1 and ((x[1][1]=='Z')!=(x[2][1]=='Z')):
                    kind='leafZ1' if x[1][1]=='Z' else 'leafZ2'; break
            if kind is None:
                zz=[i for i,x in enumerate(S) if x[0]=='sh' and x[1][1]=='Z' and x[2][1]=='Z']
                if zz and deg[zz[0]]==2: kind='degz2'
                elif zz and deg[zz[0]]==1: kind='degz1(parent)'
                else: continue
            desc=[(S[i][0], S[i][1][1]+('/'+S[i][2][1] if S[i][0]=='sh' else ''), deg[i]) for i in range(m)]
            edges=sorted(set(tuple(sorted((a,b))) for a in adj for b in adj[a]))
            verdict='open'
            # ROOM: rooms = edges between two S points, or a Steiner node with its S neighbours (trees here have <=1 Steiner node)
            inP=lambda i: S[i][0] in ('sh','u1'); inQ=lambda i: S[i][0] in ('sh','u2')
            isZ1=lambda i: S[i][0]=='sh' and S[i][1][1]=='Z' or (S[i][0]=='u1' and S[i][1][1]=='Z')
            isZ2=lambda i: S[i][0]=='sh' and S[i][2][1]=='Z' or (S[i][0]=='u2' and S[i][1][1]=='Z')
            rooms=[(a,b) for (a,b) in edges if a<m and b<m]+[tuple(adj[x]) for x in range(m,N)]
            for bd in rooms:
                if all(inQ(i) for i in bd) and not any(isZ2(i) for i in bd): verdict='closed ROOM-Q %s'%(bd,); break
                if all(inP(i) for i in bd) and not any(isZ1(i) for i in bd): verdict='closed ROOM-P %s'%(bd,); break
            if verdict=='open' and kind=='leafZ1':
                z1=[i for i in range(m) if S[i][0]=='sh' and S[i][1][1]=='Z'][0]
                e=S[z1][2][2]
                nb=adj[z1][0]
                if e==3: verdict='closed E3'
                elif e==2 and d2>=2: verdict='closed E2U (d2=%d)'%d2
                elif nb<m and S[nb][0]=='sh' and S[nb][2][1]!='Z': verdict='closed R1 (X=%s)'%(S[nb][1][1]+'/'+S[nb][2][1])
                else:
                    for U in range(m):
                        if S[U][0]=='u2' and S[U][1][1]!='Z' and deg[U]==1 and adj[U][0]<m:
                            q=adj[U][0]
                            if S[q][0]=='sh' and S[q][1][1]!='Z' and S[q][1][2]+3< S[U][1][2]+4: verdict='closed LEAF-QP (U=%s,eU=%d,q deg1=%d)'%(S[U][1][1],S[U][1][2],S[q][1][2])
            res[kind].append((verdict,tuple(s1),tuple(s2),desc,edges,N-m))
for kind in ('leafZ1','leafZ2','degz2','degz1(parent)'):
    v=res[kind]; print(kind,len(v),'closed',sum(1 for x in v if x[0].startswith('closed')))
    for x in v: print('  ',x)
