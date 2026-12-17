import sys
sys.path.insert(0,'/mnt/project-files/audit2-scripts')
from classes import classes,G,act
from collections import defaultdict
p=int(sys.argv[1]); m=(p-1)//2
s=classes(p); by=defaultdict(list)
for o in s:
    reps=set()
    for g in G:
        b=act(g,o)
        if b[0]==m and b[1]==m: reps.add(''.join(map(str,b[2:])))
    by[tuple(sorted(o))].append(sorted(reps))
tot=0
for k,v in sorted(by.items()):
    if len(v)>1:
        n=len(v); tot+=n*(n-1)//2
        print(sorted(x for x in k if True)[:0] or '', ' | '.join(min(r) for r in v), ' classes',n)
print('pairs',tot)
