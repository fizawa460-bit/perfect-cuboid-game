import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# Fix(G') for all subgroups G' of the type-stabilizer A_T, exact stabilizer counts, and the Chebyshev-cusp test per layer.
import cmath, itertools, sys
from math import factorial
from fractions import Fraction
from hur import H, tk
from octa import group, order, NAMES, mob
EPS=1e-9
def eq(a,b):
    if a is None or b is None: return a is None and b is None
    return abs(a-b)<1e-7
# special points: vertices, edge midpoints, face centers of the octahedron as points of P^1
def fixed_points(M):
    a,b,c,d=M
    if abs(c)<1e-12:
        out=[None]
        if abs(d-a)>1e-12: out.append(b/(d-a))
        return out
    disc=cmath.sqrt((d-a)**2+4*b*c)
    return [((a-d)+disc)/(2*c), ((a-d)-disc)/(2*c)]
SPECIAL=[]
for pm,M in group.items():
    if pm==tuple(range(6)): continue
    for z in fixed_points(M):
        if not any(eq(z,w) for w in SPECIAL): SPECIAL.append(z)
assert len(SPECIAL)==26, len(SPECIAL)
BPTS=[0j,None,1+0j,-1+0j,1j,-1j]
def bindex(z):
    for k,w in enumerate(BPTS):
        if eq(z,w): return k
    return None
def sp_index(z):
    for k,w in enumerate(SPECIAL):
        if eq(z,w): return k
    raise ValueError
def mul(P,Q): return tuple(P[Q[i]] for i in range(6))  # P after Q? perms of B: (P*Q)[i]=P[Q[i]]
ID=tuple(range(6))
def gen_subgroup(gens):
    S={ID}; fr=[ID]
    while fr:
        nf=[]
        for x in fr:
            for g in gens:
                y=mul(g,x)
                if y not in S: S.add(y); nf.append(y)
        fr=nf
    return frozenset(S)
ALLSUB=set()
els=list(group)
for a in els:
    for b in els:
        ALLSUB.add(gen_subgroup([a,b]))
ALLSUB=list(ALLSUB)   # all subgroups of S4 are 2-generated
def preserves(pm,T): return all(T[pm[k]]==T[k] for k in range(6))
def fix_group(p,T,G,detail=False,sig=False):
    G=list(G); Gm=[group[g] for g in G]
    m=(p-1)//2
    # stabilizers of special points
    st={}
    for k,z in enumerate(SPECIAL):
        st[k]=[g for g,M in zip(G,Gm) if eq(mob(M,z) if z is not None else mob(M,None), z)]
    # orbits of special points with nontrivial stabilizer
    seen=set(); orbs=[]
    for k,z in enumerate(SPECIAL):
        if k in seen or len(st[k])==1: continue
        orb={sp_index(mob(M,z)) for M in Gm}
        seen|=orb; orbs.append(sorted(orb))
    # orbits of B points with trivial stabilizer -> free images
    base=[]; seenb=set()
    for b in range(6):
        if b in seenb: continue
        orb={g[b] for g in G}; seenb|=orb
        kz=sp_index(BPTS[b])
        if len(st[kz])==1:
            base.append(tk(p,T[b]))
    # pair orbits: y and y* (other fixed point of a generator of stab(y))
    info=[]
    for orb in orbs:
        y=orb[0]; e=len(st[y])
        gy=[g for g in st[y] if order(g)==e][0]
        fps=[sp_index(z) for z in fixed_points(group[gy])]
        ystar=[q for q in fps if q!=y][0]
        b=bindex(SPECIAL[y]); k=T[b] if b is not None else 0
        info.append(dict(orb=orb,y=y,e=e,ystar=ystar,k=k))
    # group into pairs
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
            out.append((tuple(sorted(fib,reverse=True)),[(q,(s,d)) for q in I['orb']]))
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
    total=0; plac=[]
    for combo in itertools.product(*choices):
        data=list(base)+[fb[0] for c in combo for fb in c]
        sg=frozenset(x for c in combo for fb in c for x in fb[1])
        h=H(data)
        if h:
            plac.append((tuple(data),h,sg) if sig else (tuple(data),h)); total+=h
    return (total,plac) if detail else total
def full_pair_npc(p,data):
    m=(p-1)//2; full=tuple([2]*m+[1])
    idx=[i for i,d in enumerate(data) if tuple(sorted(d,reverse=True))==full]
    if len(idx)<2: return None
    best=0
    for u,v in itertools.combinations(idx,2):
        cl=[d for i,d in enumerate(data) if i not in (u,v)]
        r=0; prod=Fraction(1)
        for d in cl:
            ell=len(d); 
            if ell==p: continue
            from collections import Counter
            aut=1
            for a,mm in Counter(d).items(): aut*=factorial(mm)
            prod*=Fraction(factorial(ell-1),aut); r+=1
        val=p**(r-1)*prod
        best=max(best,int(val))
    return best
def layers(p,T):
    AT=[g for g in group if preserves(g,T)]
    subs=[S for S in ALLSUB if S<=frozenset(AT)]
    fix={S:fix_group(p,T,S,detail=True) for S in subs}
    # exact counts by downward recursion over inclusion
    subs_sorted=sorted(subs,key=len,reverse=True)
    exact={}
    for S in subs_sorted:
        exact[S]=fix[S][0]-sum(exact[K] for K in subs if K>S)
    return AT,subs,fix,exact
def conj_class(S,AT):
    return frozenset(frozenset(mul(mul(g,s),inv(g)) for s in S) for g in AT)
def inv(g):
    r=[0]*6
    for i,x in enumerate(g): r[x]=i
    return tuple(r)
if __name__=="__main__":
    for p,T in [(13,(2,2,4,4,6,6)),(7,(2,2,2,2,2,2)),(5,(2,2,1,1,1,1)),(5,(2,2,2,2,0,0)),(7,(1,1,2,2,3,3))]:
        AT,subs,fix,exact=layers(p,T)
        print(p,T,'|A_T|',len(AT),'legs',fix[frozenset([ID])][0])
        for S in sorted(subs,key=len):
            if fix[S][0]: print('   |G|',len(S),'fix',fix[S][0],'exact',exact[S],[ (d,h) for d,h in fix[S][1]][:3])
