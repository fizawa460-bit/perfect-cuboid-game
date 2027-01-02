from cover import *
import sys
m=3
def Dcond(F,Pc,Qc,Pe,Qe,e,isinf):
    # G(W,Z)= Qe*P - Pe*Q, cubic form coeffs g[j] of W^j Z^(3-j)
    g=[F.sub(F.mul(Qe,Pc[j]),F.mul(Pe,Qc[j])) for j in range(4)]
    g0,g1,g2,g3=g
    if isinf:
        return F.sub(F.mul(g1,g1),F.smul(4,F.mul(g2,g0)))
    en,ed=e
    Bb=F.add(F.mul(ed,g2),F.mul(en,g3))
    return F.sub(F.mul(Bb,Bb),F.smul(4,F.mul(g3,F.add(F.mul(F.mul(ed,ed),g1),F.mul(en,Bb)))))
primes=primes_below(1<<26,2)
for p in primes:
    F=PF(p); P=points(F,m); names=list(P)
    surv=[];cnt=0
    trip=list(itertools.combinations(names,3))
    for A in trip:
        for B in trip:
            if set(A)&set(B) or A>B: continue
            cnt+=1
            Pc=formcoef(F,[P[s] for s in A]); Qc=formcoef(F,[P[s] for s in B])
            rest=[x for x in names if x not in A+B]
            conds=[]
            for x in rest:
                Pe=formval(F,[P[s] for s in A],P[x]); Qe=formval(F,[P[s] for s in B],P[x])
                conds.append(Dcond(F,Pc,Qc,Pe,Qe,P[x],x=='inf'))
            if any(len(c)==0 for c in conds): surv.append((A,B,'id0')); continue
            # order by degree ascending for speed
            conds.sort(key=len)
            g=gcdall(F,conds); r,cy=strip_cyclo(F,g)
            if len(r)>1: surv.append((A,B,len(r)-1,sorted(set(cy))))
    print('p',p,'cases',cnt,'survivors',len(surv),flush=True)
    for s in surv: print(' ',s)
