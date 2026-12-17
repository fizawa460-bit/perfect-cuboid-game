import sys,itertools
from tree import check
from cat import spines
def find(p,a,c,kmax=3):
    for k in range(1,kmax+1):
        L=p-1-2*k
        if L<2: break
        for s in spines(L):
            for P in itertools.combinations(range(1,L),k):
                cols=[3-s[v-1]-s[v] for v in P]
                for sec in itertools.product((0,1),repeat=k):
                    e=[(i,i+1,s[i]) for i in range(L)];nxt=L+1
                    for v,c1,b in zip(P,cols,sec):
                        c2=[x for x in (0,1,2) if x!=c1][b]
                        e.append((v,nxt,c1));e.append((nxt,nxt+1,c2));nxt+=2
                    if check(p,e,a,c): return k,''.join(map(str,s)),P,sec
    return None
if __name__=='__main__':
    for p in map(int,sys.argv[1:]):
        m=(p-1)//2
        for a in range(0,m+1,2):
            for c in range(0,m+1,2):
                if 2*m-a-c<2 or a+c<=m+1: continue
                print(p,a,c,find(p,a,c),flush=True)
