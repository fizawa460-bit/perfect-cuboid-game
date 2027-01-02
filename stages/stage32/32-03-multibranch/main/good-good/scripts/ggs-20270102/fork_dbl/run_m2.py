from cover import *
m=2
for p in primes_below(1<<26,2):
    F=PF(p); P=points(F,m); names=list(P)
    surv=[];cnt=0
    pairs=list(itertools.combinations(names,2))
    for A in pairs:
        for B in pairs:
            if set(A)&set(B) or A>B: continue
            rest=[x for x in names if x not in A+B]
            for pr in pairings(rest):
                cnt+=1
                conds=[]
                for x,y in pr:
                    e=F.sub(F.mul(formval(F,[P[s] for s in A],P[x]),formval(F,[P[s] for s in B],P[y])),
                            F.mul(formval(F,[P[s] for s in A],P[y]),formval(F,[P[s] for s in B],P[x])))
                    conds.append(e)
                if any(len(c)==0 for c in conds): surv.append((A,B,pr,'id0')); continue
                g=gcdall(F,conds); r,cy=strip_cyclo(F,g)
                if len(r)>1: surv.append((A,B,pr,len(r)-1,sorted(set(cy))))
    print('p',p,'cases',cnt,'survivors',len(surv))
    for s in surv: print(' ',s)
