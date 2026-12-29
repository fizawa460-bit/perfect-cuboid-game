import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# octahedral group on B = [0, inf, 1, -1, i, -i]; quotient counts of symmetric legs
import cmath, itertools
from hur import H, tk
INF = complex('inf')
PTS = [0j, None, 1+0j, -1+0j, 1j, -1j]   # None = infinity
NAMES = ['0','inf','1','-1','i','-i']
def mob(M, z):
    a,b,c,d = M
    if z is None:
        return None if c == 0 else a/c
    den = c*z + d
    if abs(den) < 1e-12: return None
    return (a*z+b)/den
def idx(z):
    for k,q in enumerate(PTS):
        if (q is None and z is None) or (q is not None and z is not None and abs(q-z)<1e-9): return k
    raise ValueError(z)
def mul(M,N):
    a,b,c,d=M; e,f,g,h=N
    return (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)
def perm(M): return tuple(idx(mob(M,z)) for z in PTS)
gens = [(1j,0,0,1),(0,1,1,0),(1,1,-1,1)]
# generate group as matrices up to scalar via permutations
group = {perm((1,0,0,1)):(1,0,0,1)}
frontier=[(1,0,0,1)]
while frontier:
    nf=[]
    for M in frontier:
        for g in gens:
            N=mul(g,M); pN=perm(N)
            if pN not in group:
                group[pN]=N; nf.append(N)
    frontier=nf
assert len(group)==24, len(group)
def order(pm):
    e=tuple(range(6)); q=pm; o=1
    while q!=e:
        q=tuple(pm[x] for x in q); o+=1
    return o
def fixedpts(M):
    a,b,c,d=M
    # solve c z^2 + (d-a) z - b = 0
    if abs(c)<1e-12:
        r=[None]
        if abs(d-a)>1e-12: r.append(b/(d-a))
        return r
    disc=cmath.sqrt((d-a)**2+4*b*c)
    return [((a-d)+disc)/(2*c), ((a-d)-disc)/(2*c)]
def classify(pm, M):
    o=order(pm)
    fx=[k for k in range(6) if pm[k]==k]
    return o, fx
def orbits(pm):
    seen=set(); out=[]
    for k in range(6):
        if k in seen: continue
        orb=[k]; q=pm[k]
        while q!=k: orb.append(q); q=pm[q]
        seen|=set(orb); out.append(orb)
    return out

def fix_count(p, T, pm, verbose=False):
    """number of legs of type T (k-vector over B) fixed by gamma (perm pm), via quotient covers"""
    o, fx = classify(pm, group[pm])
    if any(T[pm[k]]!=T[k] for k in range(6)): return None
    orbs = orbits(pm)
    big = [ob for ob in orbs if len(ob)>1]
    base = [tk(p, T[ob[0]]) for ob in big]
    total = 0
    if o == 2 and len(fx) == 2:   # vertex involution
        opts=[]
        for j in fx:
            k=T[j]; lst=[]
            for s in range(0,3):
                for d in range(0,3-s):
                    if s>p-2*k or d>k: continue
                    if (p-2*k-s)%2 or (k-d)%2: continue
                    fib=(1,)*s+(2,)*d+(2,)*((p-2*k-s)//2)+(4,)*((k-d)//2)
                    lst.append((s+d,fib))
            opts.append(lst)
        for (f1,fb1) in opts[0]:
            for (f2,fb2) in opts[1]:
                if f1+f2!=2: continue
                h=H(base+[fb1,fb2]); total+=h
                if verbose: print('  placement',fb1,fb2,h)
        return total
    elif o == 2:   # edge involution, fixed points not in B
        fib=(2,)*((p-1)//2)+(1,)
        return H(base+[fib,fib])
    elif o == 3:
        if p%3!=1: return 0
        fib=(3,)*((p-1)//3)+(1,)
        return H(base+[fib,fib])
    else:
        raise ValueError
prime_elems = [pm for pm in group if order(pm) in (2,3)]
def cyc_subgroups():
    seen=set(); out=[]
    for pm in prime_elems:
        o=order(pm)
        gen=[pm]; q=pm
        S=frozenset([tuple(range(6))]+[ (q:=tuple(pm[x] for x in q)) if False else None for _ in []])
        # subgroup elements
        els={tuple(range(6))}; q=pm
        while q!=tuple(range(6)): els.add(q); q=tuple(pm[x] for x in q)
        key=frozenset(els)
        if key in seen: continue
        seen.add(key); out.append(pm)
    return out
CYC = cyc_subgroups()
def name(pm):
    M=group[pm]; return M
if __name__=="__main__":
    tests=[(7,(0,2,2,2,3,3)),(7,(1,1,2,2,3,3)),(7,(1,2,1,2,3,3)),(7,(1,1,1,3,3,3)),(5,(2,2,1,1,1,1)),(5,(2,2,2,1,1,0)),(5,(2,2,2,2,0,0)),(13,(2,2,4,4,6,6))]
    for p,T in tests:
        print(p,T, 'total',H([tk(p,k) for k in T]))
        for pm in CYC:
            c=fix_count(p,T,pm)
            if c: print('   ', [NAMES[i] for i in pm], 'ord',order(pm),'fix',[NAMES[i] for i in range(6) if pm[i]==i], '->', c)
