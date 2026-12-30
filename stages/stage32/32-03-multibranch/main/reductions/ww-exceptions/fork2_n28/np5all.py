# W-W at n=p+r (r<=5) for rows 2,34,6: deficits(4-deg)+label rule (np4all rules), Lemma A, Lemma N (early), leaf lemma reported separately.
# Pairings deduped by multiset of terminal types (sides of equal degree are interchangeable); open configs deduped by canonical shape.
import itertools, sys, collections
from collections import defaultdict
exec(open('r2np3b.py').read().split("def analyze")[0])
_g={}; exec(open('semitrees.py').read().split("if __name__")[0],_g); grow=_g['grow']
_s={}; exec(open('shapes.py').read().split("def swap_lab")[0],_s); canon_tree=_s['canon_tree']
_SC={}
def trees(m):
    if m not in _SC: _SC[m]=grow(m)
    return _SC[m]
def parts(n,mx=None):
    if mx is None: mx=n
    if n==0: yield []; return
    for k in range(min(n,mx),0,-1):
        for r in parts(n-k,k): yield [k]+r
def sides(total): return [list(x) for x in parts(total)]
def kind(c): return 'Z' if c[1]=='Z' else 'Y%d'%c[2]
def tlabel(x):
    if x[0]=='sh': return 'sh:%s:%s'%(kind(x[1]),kind(x[2]))
    return '%s:%s'%(x[0],kind(x[1]))
def analyze(L1,L2,D1,D2,TOT,row,CNT,opens):
    emax=4 if row=='row34' else 3
    seen=set()
    for k in range(2,min(len(L1),len(L2))+1):
      for A in itertools.combinations(range(len(L1)),k):
        for B in itertools.permutations(range(len(L2)),k):
          pairs=list(zip(A,B))
          S=[('sh',L1[a],L2[b]) for a,b in pairs]+[('u1',c) for i,c in enumerate(L1) if i not in A]+[('u2',c) for i,c in enumerate(L2) if i not in B]
          m=len(S); u=m-k
          if 2*u>k+2: CNT['count_u']+=1; continue   # Sigma(4-deg) over unshared >= 2u-s+2 > 4
          key=tuple(sorted(tlabel(x) for x in S))
          if key in seen: continue
          seen.add(key)
          bad=False
          for a,b in pairs:
            c1,c2=L1[a],L2[b]
            if c1[1]=='Z' and c2[1]!='Z' and c2[2]>emax: bad=True
            if c2[1]=='Z' and c1[1]!='Z' and c1[2]>emax: bad=True
          if bad: CNT['lemmaA']+=1; continue
          lab=[tlabel(x) for x in S]
          own={1:[],2:[]}; z={}
          for i,x in enumerate(S):
              if x[0]=='sh': legs=[(1,x[1]),(2,x[2])]
              else: legs=[(int(x[0][1]),x[1])]
              for l,c in legs:
                  own[l].append(i)
                  if c[1]=='Z': z[l]=i
          def mob(c): return c[1]=='Z' or c[2]==1
          for N,adj in trees(m):
            # Lemma N
            okN=True
            for l in (1,2):
                zz=z[l]; prev={zz:None}; st=[zz]
                while st:
                    x=st.pop()
                    for y in adj[x]:
                        if y not in prev: prev[y]=x; st.append(y)
                ownset=set(own[l])
                for y in own[l]:
                    if y==zz: continue
                    q=prev[y]
                    while q!=zz:
                        if q in ownset: okN=False; break
                        q=prev[q]
                    if not okN: break
                if not okN: break
            if not okN: CNT['lemmaN']+=1; continue
            deg=[len(adj[i]) for i in range(m)]
            def reachS(i,nb):
                reach=[];stack=[(nb,i)]
                while stack:
                    x,par=stack.pop()
                    if x<m: reach.append(x); continue
                    for y in adj[x]:
                        if y!=par: stack.append((y,x))
                return reach
            def lp(i):
                if S[i][0]!='sh' or not(mob(S[i][1]) and mob(S[i][2])): return False
                if row!='row34' or deg[i]<=2: return True
                if S[i][1][1]=='Z' and S[i][2][1]=='Z' and deg[i]==3:
                    bad_dirs=0
                    for nb in adj[i]:
                        if not any(S[q][0]=='sh' and mob(S[q][1]) and mob(S[q][2]) and deg[q]<=2 for q in reachS(i,nb)): bad_dirs+=1
                    return bad_dirs<=2
                return False
            d1=d2=0; imp=False
            for i in range(m):
                if S[i][0]=='sh': continue
                c=S[i][1]; h=0
                for nb in adj[i]:
                    if any(lp(q) for q in reachS(i,nb)): h+=1
                if mob(c) and h>2: imp=True
                h=min(h,2)
                dfc=max(0,4-deg[i]+h)
                if S[i][0]=='u1': d1+=dfc
                else: d2+=dfc
            if imp or d1>D1 or d2>D2 or d1+d2>TOT: CNT['count']+=1; continue
            v=None
            for i in range(m):
                x=S[i]
                if x[0]=='sh' and deg[i]==1 and ((x[1][1]=='Z')!=(x[2][1]=='Z')):
                    v='leafZ1' if x[1][1]=='Z' else 'leafZ2'; break
            if v is None:
                v='open-MM' if any(x[0]=='sh' and x[1][1]=='Z' and x[2][1]=='Z' for x in S) else 'open'
            labd={i:lab[i] for i in range(m)}
            for i in range(m,N): labd[i]='St'
            edges=sorted((i,j) for i in range(N) for j in adj[i] if i<j)
            ck=canon_tree(N,edges,labd)
            CNT[v]+=1
            if (v,ck) not in opens:
                opens[(v,ck)]=(tuple(x for x in []),edges,[(S[i][0],S[i][1][1] if S[i][0]!='sh' else S[i][1][1]+'/'+S[i][2][1],S[i][1][2] if S[i][0]!='sh' else (S[i][1][2],S[i][2][2]),deg[i]) for i in range(m)],N-m)
if __name__=='__main__':
    row=sys.argv[1]; r=int(sys.argv[2])
    if row=='row2': s1s,s2s,D1,D2=sides(r-1),sides(r),1,3
    elif row=='row6': s1s,s2s,D1,D2=sides(r),sides(r),2,2
    else: s1s,s2s,D1,D2=sides(r),sides(r),3,3
    CNT=defaultdict(int); allo=[]
    for s1 in s1s:
      for s2 in s2s:
        opens={}
        analyze(comps(1,s1),comps(2,s2),D1,D2,4,row,CNT,opens)
        for (v,ck),c in opens.items(): allo.append((v,tuple(s1),tuple(s2),c[1],c[2],c[3]))
        print('#',s1,s2,len(opens),file=sys.stderr,flush=True)
    print(dict(CNT))
    for c in allo: print(repr(c))
    print('shapes per class',collections.Counter(c[0] for c in allo))
