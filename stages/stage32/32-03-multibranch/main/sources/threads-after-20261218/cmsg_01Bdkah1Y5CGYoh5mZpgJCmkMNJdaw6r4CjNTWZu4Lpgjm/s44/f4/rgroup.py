import sys,itertools,os
from anti import grid
from diag import dcheck
sk=sys.argv[1];S=int(sys.argv[2]);k=int(sys.argv[3]);cmax=int(sys.argv[4])
lines=[l.split() for l in open(sk) if l.strip()]
K=k
def relabel(e,p):
    f=lambda ch: ch if ch in 'ab' else str(p[int(ch)])
    x=''.join(sorted([f(ch) for ch in e], key=lambda c:(c not in 'ab',c)))
    return x
groups={}
for L in lines:
    m=int(L[0]); E=L[1:]
    for i in range(len(E)):
        R=E[:i]+E[i+1:]
        best=None
        for p in itertools.permutations(range(K)):
            key=tuple(sorted(relabel(e,p) for e in R))
            if best is None or key<best[0]: best=(key,p)
        key,p=best
        G=[relabel(e,p) for e in E]
        groups.setdefault(key,[]).append((m,G,relabel(E[i],p)))
print('groups',len(groups),flush=True)
nb=0
for gi,(key,mem) in enumerate(sorted(groups.items())):
    fn='/tmp/rg_%d.txt'%os.getpid()
    with open(fn,'w') as f:
        for m,G,e in mem: f.write(str(m)+' '+' '.join(G)+'\n')
    types={}
    for m,G,e in mem: types[e]=types.get(e,0)+m
    bad=[]
    for c in itertools.combinations_with_replacement(range(1,cmax+1),k):
        M=grid(fn,S,c)
        if not M: continue
        fl,w=dcheck(M,S)
        if fl: bad.append((c,fl[0]))
    if bad: nb+=1
    print(gi,' '.join(key),'|',types,'BAD' if bad else 'ok',bad[:2],flush=True)
print('nbad',nb,'of',len(groups))
