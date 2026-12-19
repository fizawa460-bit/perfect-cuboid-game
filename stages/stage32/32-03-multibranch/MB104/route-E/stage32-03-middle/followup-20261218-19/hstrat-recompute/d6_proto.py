import itertools
from collections import Counter

def compose(a,b): return tuple(a[b[i]] for i in range(len(a)))
def inv(a):
    r=[0]*len(a)
    for i,v in enumerate(a): r[v]=i
    return tuple(r)
def conj(g,a): return compose(compose(g,a),inv(g))

def involutions(p,k):
    res=[]
    def rec(rem,pairs):
        if len(pairs)==k:
            perm=list(range(p))
            for x,y in pairs: perm[x],perm[y]=y,x
            res.append(tuple(perm)); return
        if len(rem)<2*(k-len(pairs)): return
        x=rem[0]
        if len(rem)-1>=2*(k-len(pairs)): rec(rem[1:],pairs)
        for i in range(1,len(rem)):
            rec(rem[1:i]+rem[i+1:],pairs+[(x,rem[i])])
    rec(list(range(p)),[])
    return res

def transitive(tup,p):
    seen={0}; fr=[0]
    while fr:
        x=fr.pop()
        for g in tup:
            y=g[x]
            if y not in seen: seen.add(y); fr.append(y)
    return len(seen)==p

def std_involution(p,k):
    perm=list(range(p))
    for j in range(k): perm[2*j],perm[2*j+1]=2*j+1,2*j
    return tuple(perm)

def centralizer(p,g):
    return [h for h in itertools.permutations(range(p)) if compose(h,g)==compose(g,h)]

def enumerate_classes(p,ks):
    """fix index0 to std; canonical under its centralizer. ks[0] should be max-ish."""
    invs=[involutions(p,k) for k in ks]
    std=std_involution(p,ks[0])
    cent=centralizer(p,std)
    classes=set(); raw=0
    # iterate indices 1..4, index5 determined by product g0*g1*...*g5=1
    # product convention: compose left-to-right as functions applied rightmost first:
    # P = g0 o g1 o ... o g5 = id  => g5 = (g0 o...o g4)^{-1}
    inv5=set(invs[5])
    for combo in itertools.product(*[invs[i] for i in range(1,5)]):
        tup=[std]+list(combo)+[None]
        P=tuple(range(p))
        for i in range(5): P=compose(P,tup[i]) if False else compose(tup[i],P) if i==0 else P
        # recompute cleanly: P = g0∘g1∘g2∘g3∘g4
        P=tup[0]
        for i in range(1,5): P=compose(P,tup[i])
        g5=inv(P)
        if g5 not in inv5: continue
        tup[5]=g5
        if not transitive(tup,p): continue
        raw+=1
        can=min(tuple(conj(h,g) for g in tup) for h in cent)
        classes.add(can)
    return classes,raw,cent

def normalize_canonical(p,ks,tup,cent):
    """conjugate so tup[0]=std, then min over centralizer"""
    g0=tup[0]; k=ks[0]
    # build c with c g0 c^{-1}=std: map pairs of g0 to (0,1),(2,3),..., fixed pts to rest
    seen=[False]*p; pairs=[]; fixed=[]
    for i in range(p):
        if seen[i]: continue
        if g0[i]==i: fixed.append(i); seen[i]=True
        else: pairs.append((i,g0[i])); seen[i]=seen[g0[i]]=True
    c=[None]*p
    for j,(x,y) in enumerate(pairs): c[x]=2*j; c[y]=2*j+1
    rest=[i for i in range(2*k,p)]
    for x,r in zip(fixed,rest): c[x]=r
    c=tuple(c)
    t2=tuple(conj(c,g) for g in tup)
    assert t2[0]==std_involution(p,k)
    return min(tuple(conj(h,g) for g in t2) for h in cent)

def x1_action(tup, variant):
    t=list(tup)
    for a,b in [(0,1),(3,4)]:
        if variant=='ab': h=compose(tup[a],tup[b])
        elif variant=='ba': h=compose(tup[b],tup[a])
        t[a]=conj(h,tup[a]); t[b]=conj(h,tup[b])
    return tuple(t)

def r2_action(tup, variant):
    # R = half-turn e<->-e (?) ; R^2 = full twist around {e,-e} = indices (1,3) plus? 
    # placeholder, not used yet
    raise NotImplementedError

for p,ks in [(7,(3,1,3,2,0,3)),(7,(3,2,3,1,0,3))]:
    classes,raw,cent=enumerate_classes(p,ks)
    print('p',p,'ks',ks,'N',len(classes),'raw',raw,'cent',len(cent))
    for variant in ['ab','ba']:
        fixed=0
        for can in classes:
            img=x1_action(can,variant)
            if normalize_canonical(p,ks,img,cent)==can: fixed+=1
        print('  X1',variant,'fixed',fixed)
