import sys
from collections import Counter
def runs(seq,pair):
    # component sizes of subgraph with edges colored in pair, on vertices 0..len(seq)
    sizes=[];cur=1
    for x in seq:
        if x in pair: cur+=1
        else: sizes.append(cur);cur=1
    sizes.append(cur);return sorted(sizes,reverse=True)
def target(p,k): m=(p-1)//2; return sorted([4]*(k//2)+[2]*(m-k)+[1],reverse=True)
def ok01(sz,m,r):
    odd=sum(1 for x in sz if x%2)
    return len(sz)==m-r+1 and odd==1 and max(sz)>=3
def search(p,a,c):
    m=(p-1)//2;r=(2*m-a-c)//2
    t12=Counter(target(p,a));t02=Counter(target(p,c))
    best=[None]
    seq=[]
    def partial_ok():
        # prune: completed runs must be allowed sizes
        return True
    def dfs():
        if len(seq)==p-1:
            if Counter(runs(seq,(1,2)))==t12 and Counter(runs(seq,(0,2)))==t02 and ok01(runs(seq,(0,1)),m,r):
                best[0]=list(seq);return True
            return False
        for col in (0,1,2):
            if seq and seq[-1]==col: continue
            seq.append(col)
            # prune with completed runs
            good=True
            for pair,tg in (((1,2),t12),((0,2),t02)):
                rs=runs(seq,pair)[:]
                # all runs except the last (ongoing) are complete
                sizes=[];cur=1
                for x in seq:
                    if x in pair: cur+=1
                    else: sizes.append(cur);cur=1
                cs=Counter(sizes)
                if any(cs[k]>tg.get(k,0) for k in cs) or cur>4: good=False;break
            if good and dfs(): return True
            seq.pop()
        return False
    dfs();return best[0]
if __name__=='__main__':
    for p in (7,11,13,17,19):
        m=(p-1)//2
        for a in range(0,m+1,2):
            for c in range(0,m+1,2):
                if 2*m-a-c<2 or (a==0 and c==0): continue
                s=search(p,a,c)
                print(p,a,c,''.join(map(str,s)) if s else None,flush=True)
