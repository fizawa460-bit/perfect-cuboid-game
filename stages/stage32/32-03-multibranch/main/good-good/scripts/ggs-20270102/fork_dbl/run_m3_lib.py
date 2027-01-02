import itertools
from cover import points, formval, formcoef
def Dcond(F,Pc,Qc,Pe,Qe,e,isinf):
    g=[F.sub(F.mul(Qe,Pc[j]),F.mul(Pe,Qc[j])) for j in range(4)]
    g0,g1,g2,g3=g
    if isinf: return F.sub(F.mul(g1,g1),F.smul(4,F.mul(g2,g0)))
    en,ed=e
    Bb=F.add(F.mul(ed,g2),F.mul(en,g3))
    return F.sub(F.mul(Bb,Bb),F.smul(4,F.mul(g3,F.add(F.mul(F.mul(ed,ed),g1),F.mul(en,Bb)))))
def conds_m3(F,m=3):
    P=points(F,m); names=list(P)
    trip=list(itertools.combinations(names,3))
    for A in trip:
        for B in trip:
            if set(A)&set(B) or A>B: continue
            Pc=formcoef(F,[P[s] for s in A]); Qc=formcoef(F,[P[s] for s in B])
            out=[]
            for x in [x for x in names if x not in A+B]:
                Pe=formval(F,[P[s] for s in A],P[x]); Qe=formval(F,[P[s] for s in B],P[x])
                out.append(Dcond(F,Pc,Qc,Pe,Qe,P[x],x=='inf'))
            yield (A,B),out
def conds_m2(F,m=2):
    P=points(F,m); names=list(P)
    from cover import pairings
    pairs=list(itertools.combinations(names,2))
    for A in pairs:
        for B in pairs:
            if set(A)&set(B) or A>B: continue
            rest=[x for x in names if x not in A+B]
            for pr in pairings(rest):
                out=[]
                for x,y in pr:
                    out.append(F.sub(F.mul(formval(F,[P[s] for s in A],P[x]),formval(F,[P[s] for s in B],P[y])),
                                     F.mul(formval(F,[P[s] for s in A],P[y]),formval(F,[P[s] for s in B],P[x]))))
                yield (A,B,tuple(pr)),out
def conds_m1(F,m=1):
    from cover import Lval, harmonic, pairings
    P=points(F,m); names=list(P)
    for a,c in itertools.permutations(names,2):
        if a>c: continue
        rest=[x for x in names if x not in (a,c)]
        vals={'Z':(F.const(0),F.const(1)),'I':(F.const(1),F.const(0))}
        for x in rest: vals[x]=(Lval(F,P[a],P[x]),Lval(F,P[c],P[x]))
        for pr in pairings(list(vals)):
            out=[harmonic(F,vals[u1],vals[u2],vals[w1],vals[w2]) for (u1,u2),(w1,w2) in itertools.combinations(pr,2)]
            yield (a,c,tuple(pr)),[q for q in out if len(q)]
