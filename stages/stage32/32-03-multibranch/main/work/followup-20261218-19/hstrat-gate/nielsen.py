import itertools
from collections import Counter, defaultdict

def compose(a,b): # apply b then a
    return tuple(a[b[i]] for i in range(len(a)))
def inv(a):
    r=[0]*len(a)
    for i,v in enumerate(a): r[v]=i
    return tuple(r)
def conj(g,a): return compose(compose(g,a),inv(g))
def involutions(p,k):
    # permutations consisting of k disjoint transpositions
    res=[]
    def rec(remaining, pairs):
        if len(pairs)==k:
            perm=list(range(p))
            for x,y in pairs: perm[x],perm[y]=y,x
            res.append(tuple(perm)); return
        if len(remaining)<2*(k-len(pairs)): return
        x=remaining[0]
        # leave x fixed if enough remain
        if len(remaining)-1>=2*(k-len(pairs)):
            rec(remaining[1:],pairs)
        for i in range(1,len(remaining)):
            y=remaining[i]
            rec(remaining[1:i]+remaining[i+1:],pairs+[(x,y)])
    rec(list(range(p)),[])
    return res
def transitive(tup,p):
    seen={0}; frontier=[0]
    while frontier:
        x=frontier.pop()
        for g in tup:
            y=g[x]
            if y not in seen: seen.add(y); frontier.append(y)
    return len(seen)==p
def centralizer(p,g):
    return [h for h in itertools.permutations(range(p)) if compose(h,g)==compose(g,h)]
def canonical(tup,group):
    return min(tuple(conj(h,g) for g in tup) for h in group)

def enumerate_classes(p,ks):
    # fix first entry with k>0 to standard form to reduce conjugacy
    invs=[involutions(p,k) for k in ks]
    # choose index to fix: smallest list with k>0? use index of max k? centralizer smaller for larger k
    fix=max(range(len(ks)),key=lambda i:ks[i])
    std=invs[fix][0]
    # standard: pairs (0,1),(2,3),...
    perm=list(range(p))
    for j in range(ks[fix]): perm[2*j],perm[2*j+1]=2*j+1,2*j
    std=tuple(perm)
    cent=centralizer(p,std)
    others=[i for i in range(len(ks)) if i!=fix]
    # iterate all but last other; last determined by product=1
    last=others[-1]; mid=others[:-1]
    classes=set(); raw=0
    for combo in itertools.product(*[invs[i] for i in mid]):
        tup=[None]*len(ks); tup[fix]=std
        for i,g in zip(mid,combo): tup[i]=g
        # product g0*g1*...*g5 = 1 (composition order as written left to right apply rightmost first?)
        # solve for tup[last]: prod = A * tup[last] * B = 1 where A=prod before, B=prod after
        A=tuple(range(p))
        for i in range(last): A=compose(A,tup[i])
        B=tuple(range(p))
        for i in range(last+1,len(ks)): B=compose(B,tup[i])
        gl=compose(compose(inv(A),tuple(range(p))),inv(B))
        # check involution type
        if gl not in set(invs[last]): continue
        tup[last]=gl
        if not transitive(tup,p): continue
        raw+=1
        classes.add(canonical(tuple(tup),cent))
    return sorted(classes), raw, fix, len(cent)

if __name__=='__main__':
    for p,ks in [(5,(2,2,2,0,1,1)),(5,(2,2,1,1,1,1)),(7,(0,1,2,3,3,3)),(7,(1,2,1,2,3,3))]:
        cls,raw,fix,cent=enumerate_classes(p,ks)
        print(p,ks,'classes',len(cls),'raw',raw,'fix',fix,'cent',cent)
