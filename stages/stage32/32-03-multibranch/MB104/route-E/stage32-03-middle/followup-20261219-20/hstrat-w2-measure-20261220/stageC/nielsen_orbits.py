#!/usr/bin/env python3
import itertools, collections
reps=[tuple(tuple(map(int,w)) for w in line.split()) for line in open('nielsen_reps_111333.txt')]
def comp(a,b): return tuple(a[b[i]] for i in range(7))
def inv(a):
    r=[0]*7
    for i,v in enumerate(a): r[v]=i
    return tuple(r)
def enc(r):
    e=0
    for g in r:
        for v in g: e=(e<<3)|v
    return e
def canonical(g):
    a=[i for i in range(7) if g[0][i]!=i]
    x,y=a; rest=[i for i in range(7) if i not in a]
    best=None
    for swap in range(2):
        for pp in itertools.permutations([2,3,4,5,6]):
            s=[0]*7; s[x]=swap; s[y]=1-swap
            for r,v in zip(rest,pp): s[r]=v
            s=tuple(s); si=inv(s)
            h=tuple(comp(comp(s,gg),si) for gg in g)
            e=enc(h)
            if best is None or e<best: best=e
    return best
index={enc(r):i for i,r in enumerate(reps)}
# reps are canonical? verify a few
print('canonical check', [canonical(r)==enc(r) for r in reps[:5]])
def sigma(g,i,invflag=False):
    g=list(g); a,b=g[i],g[i+1]
    if not invflag:
        g[i]=b; g[i+1]=comp(comp(b,a),inv(b))
    else:
        g[i]=comp(comp(inv(a),b),a); g[i+1]=a
    return tuple(g)
def apply_word(g,word):
    for i,invflag in word: g=sigma(g,i,invflag)
    return index[canonical(g)]
def Aword(i,j):
    w=[]
    for t in range(i+1,j): w.append((t,True))
    w += [(i,False),(i,False)]
    for t in range(j-1,i,-1): w.append((t,False))
    return w
for i in range(6):
    for j in range(i+1,6):
        perm=[apply_word(r,Aword(i,j)) for r in reps]
        seen=[0]*len(reps); cycles=[]
        for s in range(len(reps)):
            if not seen[s]:
                cur=s; l=0
                while not seen[cur]:
                    seen[cur]=1; cur=perm[cur]; l+=1
                cycles.append(l)
        print(f'A{i}{j} cycles {sorted(collections.Counter(cycles).items())} fixed {sum(1 for k in range(len(reps)) if perm[k]==k)}')
