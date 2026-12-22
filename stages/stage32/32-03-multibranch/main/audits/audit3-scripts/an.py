# per-class analysis of ol.c outputs. usage: an.py p K file:l ...
import sys,itertools
sys.path.insert(0,'/mnt/project-files/audit2-scripts')
from classes import G,act
from collections import defaultdict
p=int(sys.argv[1]);K=int(sys.argv[2]);m=(p-1)//2
res={}
for fl in sys.argv[3:]:
    f,l=fl.split(':'); d={}
    for line in open(f):
        a,b=line.split(); d[a]=d.get(a,0)+int(b)
    res[int(l)]=d
def rep(lab):
    t=(m,m)+tuple(int(c) for c in lab)
    return min(act(g,t) for g in G)
labs=[str(K)+''.join(map(str,a)) for a in itertools.product(range(m+1),repeat=3) if sum(a)==2*m-K]
cl=defaultdict(list)
for lab in labs: cl[rep(lab)].append(lab)
bymulti=defaultdict(list)
out={}
for r,L in sorted(cl.items()):
    vals=[]
    for l in sorted(res):
        v=set(res[l].get(lab,0) for lab in L)
        if len(v)>1: print('INCONSISTENT within class',r,l,{lab:res[l].get(lab,0) for lab in L})
        vals.append(min(v))
    out[r]=vals
    name=''.join(map(str,r[2:])) # 4 digits after the (m,m) pair in rep
    bymulti[tuple(sorted(r))].append((r,vals))
print('l =',sorted(res))
for ms,lst in sorted(bymulti.items()):
    if len(lst)<2: continue
    print('multiset',ms)
    for r,v in lst: print('   class',r,'labels',cl[r][:3],'counts',v)
    for (r1,v1),(r2,v2) in itertools.combinations(lst,2):
        dl=[l for l,a,b in zip(sorted(res),v1,v2) if a!=b]
        print('   pair',cl[r1][0],cl[r2][0],'distinguished at',dl if dl else 'NONE')
