# Combinatorial placements for Fix(G): quotient data Q_pi without Hurwitz counts (cheap, any p).
import itertools, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from symfix import SPECIAL, BPTS, sp_index, bindex, fixed_points, eq, ALLSUB, preserves, ID, mul, inv
from octa import group, order, mob
from hur import tk
def placements(p,T,G):
    G=list(G); Gm=[group[g] for g in G]
    st={}
    for k,z in enumerate(SPECIAL):
        st[k]=[g for g,M in zip(G,Gm) if eq(mob(M,z), z)]
    seen=set(); orbs=[]
    for k,z in enumerate(SPECIAL):
        if k in seen or len(st[k])==1: continue
        orb={sp_index(mob(M,z)) for M in Gm}
        seen|=orb; orbs.append(sorted(orb))
    base=[]; seenb=set()
    for b in range(6):
        if b in seenb: continue
        orb={g[b] for g in G}; seenb|=orb
        if len(st[sp_index(BPTS[b])])==1: base.append(tk(p,T[b]))
    info=[]
    for orb in orbs:
        y=orb[0]; e=len(st[y])
        gy=[g for g in st[y] if order(g)==e][0]
        fps=[sp_index(z) for z in fixed_points(group[gy])]
        ystar=[q for q in fps if q!=y][0]
        b=bindex(SPECIAL[y]); k=T[b] if b is not None else 0
        info.append(dict(orb=orb,y=y,e=e,ystar=ystar,k=k))
    pairs=[]; used=set()
    for i,I in enumerate(info):
        if i in used: continue
        j=[jj for jj,J in enumerate(info) if I['ystar'] in J['orb']][0]
        used|={i,j}; pairs.append((i,j))
    def fiber_opts(I,f):
        e,k=I['e'],I['k']; out=[]
        for s in range(f+1):
            d=f-s
            if s>p-2*k or d>k: continue
            if (p-2*k-s)%e or (k-d)%e: continue
            fib=(1,)*s+(2,)*d+(e,)*((p-2*k-s)//e)+(2*e,)*((k-d)//e)
            out.append(tuple(sorted(fib,reverse=True)))
        return out
    choices=[]
    for (i,j) in pairs:
        opts=[]
        if i==j:
            for fb in fiber_opts(info[i],1): opts.append([fb])
        else:
            for (fi,fj) in ((1,1),(2,0),(0,2)):
                for a in fiber_opts(info[i],fi):
                    for b in fiber_opts(info[j],fj): opts.append([a,b])
        choices.append(opts)
    out=[]
    for combo in itertools.product(*choices):
        data=[tuple(sorted(x,reverse=True)) for x in list(base)+[fb for c in combo for fb in c]]
        data=[x for x in data if x!=(1,)*p]
        if sum(p-len(x) for x in data)!=2*p-2: continue
        out.append(tuple(sorted(data)))
    return sorted(set(out))
