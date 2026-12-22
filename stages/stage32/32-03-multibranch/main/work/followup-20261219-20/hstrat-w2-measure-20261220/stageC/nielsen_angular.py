#!/usr/bin/env python3
"""Enumerate Nielsen tuples in angular order O=[3,0,5,2,1,4]
(classes 222,T,222,T,T,222), product h5..h0=1, canonical under conj.
Compare with identified known 648 classes; find missing 24.
Check pure-braid A_{k,l} action (strands in angular order) on known set.
"""
import itertools, json
from collections import Counter
O=[3,0,5,2,1,4]
prof=[3,1,3,1,1,3]  # digit per angular position
perms=list(itertools.permutations(range(7)))
def comp(a,b): return tuple(a[b[i]] for i in range(7))
def inv(a):
    r=[0]*7
    for i,v in enumerate(a): r[v]=i
    return tuple(r)
def cyc(a):
    seen=[0]*7;lens=[]
    for i in range(7):
        if not seen[i]:
            j=i;l=0
            while not seen[j]: seen[j]=1;j=a[j];l+=1
            lens.append(l)
    return tuple(sorted(lens,reverse=True))
classes={d:[p for p in perms if cyc(p)==tuple([2]*d+[1]*(7-2*d))] for d in (1,3)}
print({d:len(v) for d,v in classes.items()})
def canonical(g):
    # min over conjugations sending g[1] (a transposition) to (0 1): 240 of them.
    # Same canonical form for all tuples with g[1] a transposition.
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
# enumerate: fix h1 = transposition (0 1) to break conj partially, iterate h0,h2 (222), h3,h4 (T), h5 determined
# product h5 h4 h3 h2 h1 h0 =1 => h5 = inv(h4 h3 h2 h1 h0)
reps=set(); raw=0; trans=0
h1=(1,0,2,3,4,5,6)
for h0 in classes[3]:
 for h2 in classes[3]:
  for h3 in classes[1]:
   for h4 in classes[1]:
    prod=comp(comp(comp(comp(h4,h3),h2),h1),h0)
    h5=inv(prod)
    if cyc(h5)!=(2,2,2,1): continue
    raw+=1
    g=(h0,h1,h2,h3,h4,h5)
    seen={0}; stack=[0]
    while stack:
        x=stack.pop()
        for gg in g:
            y=gg[x]
            if y not in seen: seen.add(y); stack.append(y)
    if len(seen)<7: continue
    trans+=1
    reps.add(canonical(g))
print('raw(h1 fixed)',raw,'transitive',trans,'canonical orbits',len(reps))
reps=sorted(reps)
index={g:i for i,g in enumerate(reps)}
# known classes: tuples in B index order -> angular order -> canonical
data=json.load(open('identify111333_classes.json'))
known=set()
for g in data['tuples']:
    g=[tuple(p) for p in g]
    h=tuple(g[O[k]] for k in range(6))
    known.add(canonical(h))
print('known distinct',len(known),'known subset of reps?',known<=reps)
missing=[g for g in reps if g not in known]
print('missing',len(missing))
for g in missing: print(' MISSING',' '.join(''.join(map(str,p)) for p in g))
with open('nielsen_angular_reps.txt','w') as f:
    for g in reps: f.write(' '.join(''.join(map(str,p)) for p in g)+'\n')
with open('nielsen_angular_missing24.txt','w') as f:
    for g in missing: f.write(' '.join(''.join(map(str,p)) for p in g)+'\n')
# pure braid action, strands in angular order
def sigma(g,i,invflag=False):
    g=list(g); a,b=g[i],g[i+1]
    if not invflag:
        g[i]=b; g[i+1]=comp(comp(b,a),inv(b))
    else:
        g[i]=comp(comp(inv(a),b),a); g[i+1]=a
    return tuple(g)
def apply_word(g,word):
    for i,f in word: g=sigma(g,i,f)
    return canonical(g)
def Aword(i,j):
    return [(t,True) for t in range(i+1,j)]+[(i,False),(i,False)]+[(t,False) for t in range(j-1,i,-1)]
known_idx={index[g] for g in known}
missing_idx={index[g] for g in missing}
for i in range(6):
    for j in range(i+1,6):
        # A_ij action may permute classes if prof[i]!=prof[j]? pure braid preserves each strand class: A_ij word net strand perm identity, classes per position preserved.
        img={index[apply_word(reps[s],Aword(i,j))] for s in known_idx}
        print(f'A{i}{j} (B {O[i]} around {O[j]}): known->missing {len(img & missing_idx)}, known->known {len(img & known_idx)}')
# orbit under all A
seen=set(); orbits=[]
for s in range(len(reps)):
    if s in seen: continue
    stack=[s]; seen.add(s); size=0
    while stack:
        cur=stack.pop(); size+=1
        for i in range(6):
            for j in range(i+1,6):
                nb=index[apply_word(reps[cur],Aword(i,j))]
                if nb not in seen: seen.add(nb); stack.append(nb)
    orbits.append(size)
print('pure braid orbits (angular basis)',orbits)
