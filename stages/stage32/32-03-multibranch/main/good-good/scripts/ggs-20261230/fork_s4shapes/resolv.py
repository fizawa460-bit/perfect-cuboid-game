# Genera of quotients X/H for the two S4 shapes of a degree-4 right factor (all ramification index 2).
# Shape A: 6 branch values, local monodromy a transposition each. Shape B: 4 transpositions + 1 double transposition.
import itertools
P=list(itertools.permutations(range(4)))
def mul(a,b): return tuple(a[b[i]] for i in range(4))
def inv(a):
    r=[0]*4
    for i in range(4): r[a[i]]=i
    return tuple(r)
ID=tuple(range(4))
def gen(gs):
    G={ID}; fr=[ID]
    while fr:
        x=fr.pop()
        for g in gs:
            y=mul(g,x)
            if y not in G: G.add(y); fr.append(y)
    return frozenset(G)
S4=frozenset(P)
def cyc(p):
    seen=set(); t=[]
    for i in range(4):
        if i in seen: continue
        j=i;l=0
        while j not in seen: seen.add(j); j=p[j]; l+=1
        t.append(l)
    return tuple(sorted(t,reverse=True))
tr=[p for p in P if cyc(p)==(2,1,1)]; dt=[p for p in P if cyc(p)==(2,2)]
subs={'S3(pt stab)':gen([(1,0,2,3),(0,2,1,3)]),'D4':gen([(1,0,2,3),(2,3,0,1)]),'A4':gen([(1,2,0,3),(1,0,3,2)]),'V4':gen([(1,0,3,2),(2,3,0,1)]),'C3':gen([(1,2,0,3)]),'C4':gen([(1,2,3,0)]),'1':frozenset([ID])}
def genus_quot(H,branch):
    # coset action of S4 on S4/H; ramification: sum over branch elements of (index - #orbits)
    cos=[]; seen=set()
    for g in P:
        c=frozenset(mul(g,h) for h in H)
        if c not in seen: seen.add(c); cos.append(c)
    d=len(cos); idx={c:i for i,c in enumerate(cos)}
    R=0
    for s in branch:
        perm=[idx[frozenset(mul(s,x) for x in c)] for c in cos]
        seen=set(); orb=0
        for i in range(d):
            if i in seen: continue
            orb+=1; j=i
            while j not in seen: seen.add(j); j=perm[j]
        R+=d-orb
    return d,(R-2*d+2)//2
def find(shape):
    for tup in itertools.product(*[tr if t=='t' else dt for t in shape]):
        prod=ID
        for g in tup: prod=mul(prod,g)
        if prod==ID and gen(tup)==S4: return tup
for name,shape in [('A (t^6)','tttttt'),('B (t^4 d)','ttttd')]:
    tup=find(shape)
    print(name,'example tuple',tup)
    for k,H in subs.items():
        d,g=genus_quot(H,tup); print('   X/%s: degree %d over target, genus %d'%(k,d,g))
