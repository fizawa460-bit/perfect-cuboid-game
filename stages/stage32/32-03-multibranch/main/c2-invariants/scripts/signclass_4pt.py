# Q(i) の平方類 <i, 1+i> での ∏(p-q) の類。B={0,inf,1,-1,i,-i}。
import itertools
from fractions import Fraction
B=['0','inf','1','-1','i','-i']
val={'0':0,'1':1,'-1':-1,'i':1j,'-i':-1j}
def cls(z):
    # z ∈ Z[i] の差（0 でない）。(1+i) の付値の偶奇と、単数部分 i^k の偶奇を返す（奇素数は差に出ない）
    # 差の候補: ±1,±i, ±2,±2i, ±1±i
    z=complex(round(z.real),round(z.imag)); v=0
    while True:
        # divide by (1+i) if possible: z/(1+i) = z(1-i)/2
        w=z*(1-1j)/2
        if w.real==int(w.real) and w.imag==int(w.imag) and z!=0 and (abs(z)>1.0001):
            z=w; v+=1
        else: break
    units={1:0,1j:1,-1:2,-1j:3}
    k=units[complex(z.real,z.imag)]
    return (v%2, k%2)   # (1+i) の偶奇, i の偶奇（-1 は平方）
def total(lab):  # lab: point -> value
    p=[b for b in B if lab[b]==3]; q=[b for b in B if lab[b]==4]
    a=[0,0]
    for x in p:
        for y in q:
            if 'inf' in (x,y): continue
            c=cls(val[x]-val[y]); a[0]^=c[0]; a[1]^=c[1]
    return tuple(a)
res={}
for pos3 in itertools.combinations(B,2):
    rest=[b for b in B if b not in pos3]
    for pos4 in itertools.combinations(rest,2):
        lab={b:0 for b in B}
        for b in pos3: lab[b]=3
        for b in pos4: lab[b]=4
        res[(pos3,pos4)]=total(lab)
from collections import Counter
print(Counter(res.values()))
for k,v in list(res.items())[:12]: print(k,v)
# 𝒜 の作用で類が変わらないか（G_K 同型な層は同じ符号指標のはず）
def mob(M,z):
    a,b,c,d=M
    if z=='inf': return 'inf' if c==0 else a/c
    den=c*z+d
    if abs(den)<1e-12: return 'inf'
    return (a*z+b)/den
def key(z):
    if z=='inf': return 'inf'
    z=complex(round(z.real,6),round(z.imag,6))
    for k,v in val.items():
        if abs(v-z)<1e-6: return k
    raise Exception(z)
gens=[(1j,0,0,1),(1,1,-1,1)]
def act(M,lab):
    new={}
    for b in B:
        z='inf' if b=='inf' else val[b]
        new[key(mob(M,z))]=lab[b]
    return new
bad=0
for (pos3,pos4),c in res.items():
    lab={b:0 for b in B}
    for b in pos3: lab[b]=3
    for b in pos4: lab[b]=4
    for M in gens:
        l2=act(M,lab)
        if total(l2)!=c: bad+=1
print('arrangements where a symmetry changes the class:',bad,'of',2*len(res))
