# independent check of Lemma F: possible o(leg1)-o(leg2) per label for each row type
import itertools
E=[1,2,4]
def span(vs):
    S={0}
    for v in vs: S|={s^v for s in S}
    return len(S)
res={}
# (2,2): O1\O2 two labels, O2\O1 two labels
for a in itertools.product(range(3),repeat=2):
  for b in itertools.product(range(3),repeat=2):
    vs=[E[x] for x in a+b]; s=0
    for v in vs: s^=v
    if s: continue
    d=[0,0,0]
    for x in a: d[x]+=1
    for x in b: d[x]-=1
    res.setdefault(('22',span(vs)),set()).add(tuple(d))
for al,be in itertools.product(range(3),repeat=2):
  for h1 in itertools.permutations(range(3),2):
    for h2 in itertools.permutations(range(3),2):
      vs=[E[al],E[be],E[h1[0]]^E[h1[1]],E[h2[0]]^E[h2[1]]]; s=0
      for v in vs: s^=v
      if s: continue
      d=[0,0,0]; d[al]+=1; d[be]-=1; d[h1[0]]+=1; d[h1[1]]-=1; d[h2[0]]+=1; d[h2[1]]-=1
      res.setdefault(('11',span(vs)),set()).add(tuple(d))
# (1,3) h=0 for row1/2 too (legs n,n+1)
for a in range(3):
  for b in itertools.product(range(3),repeat=3):
    vs=[E[a]]+[E[x] for x in b]; s=0
    for v in vs: s^=v
    if s: continue
    d=[0,0,0]; d[a]+=1
    for x in b: d[x]-=1
    res.setdefault(('13',span(vs)),set()).add(tuple(d))
for k in sorted(res): print(k, sorted(res[k]))
