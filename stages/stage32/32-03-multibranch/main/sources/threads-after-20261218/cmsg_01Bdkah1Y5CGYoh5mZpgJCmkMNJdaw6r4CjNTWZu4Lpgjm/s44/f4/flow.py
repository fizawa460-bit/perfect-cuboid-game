import sys,itertools
from collections import deque
from anti import grid
class Dinic:
    def __init__(s,n): s.n=n; s.g=[[] for _ in range(n)]
    def add(s,u,v,c):
        s.g[u].append([v,c,len(s.g[v])]); s.g[v].append([u,0,len(s.g[u])-1])
    def bfs(s,S,T):
        s.lv=[-1]*s.n; s.lv[S]=0; q=deque([S])
        while q:
            u=q.popleft()
            for v,c,r in s.g[u]:
                if c>0 and s.lv[v]<0: s.lv[v]=s.lv[u]+1; q.append(v)
        return s.lv[T]>=0
    def dfs(s,u,T,f):
        if u==T: return f
        while s.it[u]<len(s.g[u]):
            e=s.g[u][s.it[u]]; v,c,r=e
            if c>0 and s.lv[v]==s.lv[u]+1:
                d=s.dfs(v,T,min(f,c))
                if d>0: e[1]-=d; s.g[v][r][1]+=d; return d
            s.it[u]+=1
        return 0
    def maxflow(s,S,T):
        fl=0
        while s.bfs(S,T):
            s.it=[0]*s.n
            while True:
                f=s.dfs(S,T,10**30)
                if f==0: break
                fl+=f
        return fl
def feas(M,S):
    n=S//2
    ev=[(s,t) for s in range(2,S-1,2) for t in range(2,S-1,2) if M.get((s,t),0)>0]
    od=[(s,t) for s in range(1,S,2) for t in range(1,S,2)]
    idx={}; N=2
    for p in ev: idx[('e',p)]=N; N+=1
    for p in od: idx[('o',p)]=N; N+=1
    G=Dinic(N); tot=0
    for p in ev:
        G.add(0,idx[('e',p)],M[p]); tot+=M[p]
        s,t=p
        for ds in (1,-1):
            for dt in (1,-1):
                q=(s+ds,t+dt)
                if ('o',q) in idx: G.add(idx[('e',p)],idx[('o',q)],10**30)
    for q in od: G.add(idx[('o',q)],1,M.get(q,0))
    f=G.maxflow(0,1)
    return tot-f,tot
if __name__=='__main__':
    sk=sys.argv[1];S=int(sys.argv[2]);k=int(sys.argv[3]);cmax=int(sys.argv[4])
    bad=0;n=0
    for c in itertools.combinations_with_replacement(range(1,cmax+1),k):
        d,tot=feas(grid(sk,S,c),S); n+=1
        if d>0: bad+=1; print('INFEAS',c,d,tot,flush=True)
    print('rests',n,'infeasible',bad,flush=True)
