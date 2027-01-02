from cover import *
import sys
m=1
for p in primes_below(1<<26,2):
    F=PF(p); P=points(F,m); names=list(P)
    surv=[]
    for a,c in itertools.permutations(names,2):
        if a>c: continue   # 0<->inf symmetric
        rest=[x for x in names if x not in (a,c)]
        vals={'Z':(F.const(0),F.const(1)),'I':(F.const(1),F.const(0))}
        for x in rest: vals[x]=(Lval(F,P[a],P[x]),Lval(F,P[c],P[x]))
        for pr in pairings(list(vals)):
            conds=[harmonic(F,vals[u1],vals[u2],vals[w1],vals[w2]) for (u1,u2),(w1,w2) in itertools.combinations(pr,2)]
            conds=[q for q in conds if len(q)]
            if not conds: surv.append((a,c,pr,'identically0')); continue
            g=gcdall(F,conds)
            rest_,cy=strip_cyclo(F,g)
            if len(rest_)>1: surv.append((a,c,pr,len(rest_)-1,cy))
    print('p',p,'survivors',surv)
