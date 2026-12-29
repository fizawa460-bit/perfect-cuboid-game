# Apply the extra-zero principle (#1983 sec 6d) conservatively to the open-MM (shared main component)
# W-W configurations produced by the rules of np3all.py (rows 2, 34, 6; row 5 run as row 6 = superset).
# usage: python3 mmprinciple.py ROW r
import itertools, sys
from collections import defaultdict
exec(open('r2np3b.py').read().split("def analyze")[0])
def configs(L1,L2,D1,D2,TOT,row):
    emax=4 if row=='row34' else 3
    for k in range(2,min(len(L1),len(L2))+1):
      for A in itertools.combinations(range(len(L1)),k):
        for B in itertools.permutations(range(len(L2)),k):
          pairs=list(zip(A,B)); bad=False
          for a,b in pairs:
            c1,c2=L1[a],L2[b]
            if c1[1]=='Z' and c2[1]!='Z' and c2[2]>emax: bad=True
            if c2[1]=='Z' and c1[1]!='Z' and c1[2]>emax: bad=True
          if bad: continue
          S=[('sh',L1[a],L2[b]) for a,b in pairs]+[('u1',c) for i,c in enumerate(L1) if i not in A]+[('u2',c) for i,c in enumerate(L2) if i not in B]
          m=len(S)
          if m>5: continue
          for N,adj in trees(m):
            deg=[len(adj[i]) for i in range(m)]
            def mob(c): return c[1]=='Z' or c[2]==1
            def lp(i):
                if S[i][0]!='sh' or not(mob(S[i][1]) and mob(S[i][2])): return False
                return True if row!='row34' else deg[i]<=2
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
                h=min(h,2); dfc=max(0,4-deg[i]+h)
                if S[i][0]=='u1': d1+=dfc
                else: d2+=dfc
            if imp or d1>D1 or d2>D2 or d1+d2>TOT: continue
            if any(x[0]=='sh' and deg[i]==1 and ((x[1][1]=='Z')!=(x[2][1]=='Z')) for i,x in enumerate(S)): continue  # leaf lemma
            zz=[i for i,x in enumerate(S) if x[0]=='sh' and x[1][1]=='Z' and x[2][1]=='Z']
            if not zz: continue
            yield S,adj,m,zz[0],deg
def branches(S,adj,m,z):
    out=[]
    for nb in adj[z]:
        reach=[];stack=[(nb,z)]
        while stack:
            x,par=stack.pop()
            if x<m: reach.append(x)
            for y in adj[x]:
                if y!=par: stack.append((y,x))
        e=[0,0]
        for q in reach:
            x=S[q]
            if x[0]=='sh': e[0]+=x[1][2]; e[1]+=x[2][2]
            elif x[0]=='u1': e[0]+=x[1][2]
            else: e[1]+=x[1][2]
        out.append(tuple(e))
    return out
def verdict(row,p,r1,r2,br,labelok):
    if row=='row34' and labelok: return 'label'
    d=len(br)
    c={'row2':2,'row6':2,'row34':1}[row]
    mu={'row2':2,'row6':2,'row34':1}[row]
    mu=min(mu,6-d)
    T=min(6*r2+r1,6*r1+r2)
    best=-10**9
    for j,rj in ((0,r1),(1,r2)):
        tot=2*(p+rj)-2
        cap=sum((p+e[j])//2+5*(e[j]//2) for e in br)   # dirty direction, worst case = B-bar direction
        unm=mu*((p-1)//2)
        best=max(best,tot-cap-unm)
    return 'principle' if best>T-c else 'open'
if __name__=='__main__':
    row=sys.argv[1]; r=int(sys.argv[2])
    if row=='row2': s1s,s2s,D1,D2=sides(r-1),sides(r),1,3; r1,r2=r-1,r
    elif row=='row6': s1s,s2s,D1,D2=sides(r),sides(r),2,2; r1,r2=r,r
    else: s1s,s2s,D1,D2=sides(r),sides(r),3,3; r1,r2=r,r
    items=[]
    for s1 in s1s:
      for s2 in s2s:
        for S,adj,m,z,deg in configs(comps(1,s1),comps(2,s2),D1,D2,4,row):
            br=branches(S,adj,m,z)
            # label rule (rows 3/4): every S point shared, each shared pair Moebius type (Z or degree-1 side)
            labelok=all(x[0]=='sh' and (x[1][1]=='Z' or x[1][2]==1) and (x[2][1]=='Z' or x[2][2]==1) for x in S)
            items.append((tuple(s1),tuple(s2),br,labelok,[ (x[0],x[1][1]+('/'+x[2][1] if x[0]=='sh' else ''),deg[i]) for i,x in enumerate(S)]))
    print('row',row,'r',r,'open-MM configs',len(items))
    primes=[q for q in range(7,102) if all(q%t for t in range(2,int(q**.5)+1))]
    thr=defaultdict(int)
    for it in items:
        vs=[verdict(row,p,r1,r2,it[2],it[3]) for p in primes]
        th=None
        for i,p in enumerate(primes):
            if all(v!='open' for v in vs[i:]): th=p; break
        key=('label' if it[3] and row=='row34' else ('p>=%s'%th if th else 'open(p<=101)'))
        thr[(key,len(it[2]))]+=1
        if th is None: print('  OPEN', it[0],it[1],'branches',it[2],it[4])
    for k in sorted(thr,key=str): print(' ',k,thr[k])
