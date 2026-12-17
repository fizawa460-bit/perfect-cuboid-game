import sys,itertools
from collections import Counter
def runs_ok(n,edges,pair,target):
    # component sizes of subgraph with colors in pair
    adj={i:[] for i in range(n)}
    for u,v,c in edges:
        if c in pair: adj[u].append(v);adj[v].append(u)
    seen=set();sizes=[]
    for s in range(n):
        if s in seen: continue
        st=[s];seen.add(s);k=0
        while st:
            x=st.pop();k+=1
            for y in adj[x]:
                if y not in seen: seen.add(y);st.append(y)
        sizes.append(k)
    return Counter(sizes)==target
def tgt(L,n):
    c=Counter(L);c[1]+=n-sum(L);return c
def check(p,a,edges):
    m=(p-1)//2;r=m-a
    return (runs_ok(p,edges,(0,1),tgt([4]*(r//2)+[2]*a,p)) and runs_ok(p,edges,(1,2),tgt([4]*(a//2)+[2]*r,p))
            and runs_ok(p,edges,(0,2),tgt([4]*(m//2),p)))
def paths(p,a):
    L=p-1;res=None
    def rec(s):
        nonlocal res
        if res: return
        if len(s)==L:
            e=[(i,i+1,s[i]) for i in range(L)]
            if check(p,a,e): res=''.join(map(str,s))
            return
        for c in (0,1,2):
            if s and s[-1]==c: continue
            s.append(c)
            # prune: {0,2}-runs must be size 4 (or 1 once): a completed run
            rec(s);s.pop()
    rec([]);return res
if __name__=='__main__':
    for p in (13,17):
        m=(p-1)//2
        for a in range(2,m,2):
            if (m-a)%2: continue
            print(p,a,paths(p,a),flush=True)
