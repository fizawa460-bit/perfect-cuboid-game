import itertools,sys
sys.path.insert(0,'.')
from classes import classes,G,act
from collections import defaultdict
# P1(F5) points: 0..4 and 5=inf ; B position index: 0:0,1:inf,2:1,3:-1,4:i,5:-i ; i->3 mod (2+i)
pos2pt=[0,5,1,4,3,2]; pt2pos={v:k for k,v in enumerate(pos2pt)}
def mob(M,z):
    a,b,c,d=M
    if z==5: num,den=a,c
    else: num,den=(a*z+b)%5,(c*z+d)%5
    if den==0: return 5
    return num*pow(den,3,5)%5
PG=set()
for M in itertools.product(range(5),repeat=4):
    if (M[0]*M[3]-M[1]*M[2])%5==0: continue
    PG.add(tuple(pt2pos[mob(M,pos2pt[k])] for k in range(6)))
assert len(PG)==120
# check O subset of PG
assert all(g in PG for g in G), 'O not inside PGL2(F5) under this identification'
def run(p):
    m=(p-1)//2; cl=classes(p)
    canon=lambda a: min(act(g,a) for g in G)
    by=defaultdict(list)
    for o in cl: by[tuple(sorted(o))].append(o)
    out=[]
    for ms,L in by.items():
        if len(L)<2: continue
        # union-find of classes under PG
        comp={o:o for o in L}
        for o in L:
            for g in PG:
                b=act(g,o)
                c=canon(b)
                if c in comp and c!=o:
                    # merge
                    r1=o
                    while comp[r1]!=r1: r1=comp[r1]
                    r2=c
                    while comp[r2]!=r2: r2=comp[r2]
                    comp[r1]=r2
        roots=defaultdict(list)
        for o in L:
            r=o
            while comp[r]!=r: r=comp[r]
            roots[r].append(o)
        cnt_m=ms.count(m)
        out.append((ms,cnt_m,len(L),len(roots)))
    return out
for p in map(int,sys.argv[1:]):
    res=run(p)
    tri=[r for r in res if r[2]==3]
    print('p',p,'triples (ms, #m, classes, PGL2(F5)-orbits):',[(r[1],r[3]) for r in tri])
    print('   all multisets merged fully?',sum(1 for r in res if r[3]==1),'of',len(res))
