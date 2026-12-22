import itertools
from fractions import Fraction as Fr
def idx(c): return {'a':0,'b':1}.get(c, 2+int(c) if c.isdigit() else None)
S=[]
for l in open('sk3.txt'):
    p=l.split(); m=int(p[0]); E=[(idx(e[0]),idx(e[1])) for e in p[1:]]
    S.append((m,E))
def bd(E,v):
    f=[0]*4
    for (u,w),x in zip(E,v): f[u]+=x; f[w]+=x
    return f
out=[]
for m,E in S:
    best=None
    for v in itertools.product((-1,0,1),repeat=len(E)):
        if bd(E,v)==[1,1,0,0]:
            k=(sum(map(abs,v)), sum(1 for x in v if x<0))
            if best is None or k<best[0]: best=(k,v)
    out.append((m,E,best[1]))
    lab='ab0123'
    print(m,[ 'ab01'[u]+'ab01'[w] for u,w in E], best[1])
import pickle; pickle.dump(out,open('chainv.pkl','wb'))
