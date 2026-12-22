import json, itertools
O=[3,0,5,2,1,4]
def comp(a,b): return tuple(a[b[i]] for i in range(7))
def inv(a):
    r=[0]*7
    for i,v in enumerate(a): r[v]=i
    return tuple(r)
def canonical(g):
    a,b=[i for i in range(7) if g[1][i]!=i]
    rest=[i for i in range(7) if i not in (a,b)]
    best=None
    for swap in (0,1):
        for pp in itertools.permutations([2,3,4,5,6]):
            s=[0]*7; s[a]=swap; s[b]=1-swap
            for i,v in zip(rest,pp): s[i]=v
            s=tuple(s); si=inv(s)
            h=tuple(comp(comp(s,gg),si) for gg in g)
            if best is None or h<best: best=h
    return best
reps=[]
for line in open('nielsen_angular_reps.txt'):
    reps.append(tuple(tuple(int(ch) for ch in p) for p in line.split()))
index={g:i for i,g in enumerate(reps)}
missing=set()
for line in open('nielsen_angular_missing24.txt'):
    missing.add(index[tuple(tuple(int(ch) for ch in p) for p in line.split())])
data=json.load(open('identify111333_classes.json'))
known_idx=[]
for g in data['tuples']:
    h=tuple(tuple(g[O[k]]) for k in range(6))
    known_idx.append(index[canonical(h)])
print('known distinct',len(set(known_idx)),'missing',sorted(missing))
def sigma(g,i,invflag=False):
    g=list(g); a,b=g[i],g[i+1]
    if not invflag: g[i]=b; g[i+1]=comp(comp(b,a),inv(b))
    else: g[i]=comp(comp(inv(a),b),a); g[i+1]=a
    return tuple(g)
def apply_word(g,word):
    for i,f in word: g=sigma(g,i,f)
    return index[canonical(g)]
def Aword(i,j):
    return [(t,True) for t in range(i+1,j)]+[(i,False),(i,False)]+[(t,False) for t in range(j-1,i,-1)]
for (i,j) in [(0,1),(3,4),(1,2)]:
    pre=[n for n,idx in enumerate(known_idx) if apply_word(reps[idx],Aword(i,j)) in missing]
    print(f'A{i}{j} preimage representatives (in kept list):',pre)
    print(' kept indices in sols file:',[data['kept'][n] for n in pre])
json.dump({'known_idx':known_idx,'missing':sorted(missing)},open('known_missing_index.json','w'))
