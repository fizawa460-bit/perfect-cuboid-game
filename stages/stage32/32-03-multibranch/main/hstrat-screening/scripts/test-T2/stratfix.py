# G6-05 check: count legs fixed by each subgroup S of the octahedral group via descent to P^1/S
# (Hurwitz counts of degree-p covers of the quotient orbifold), then Mobius-invert to get
# the number of legs with stabilizer exactly S, and compare with hz6 totals and known orbit data.
import sys, itertools, cmath
from functools import lru_cache
from fractions import Fraction
from math import factorial, comb, gcd
sys.setrecursionlimit(10000)
# ---------- symmetric group characters (Murnaghan-Nakayama, from hz6.py) ----------
def partitions(n,mx=None):
    if mx is None: mx=n
    if n==0: yield (); return
    for k in range(min(n,mx),0,-1):
        for r in partitions(n-k,k): yield (k,)+r
@lru_cache(None)
def mn(lam,mu):
    if not mu: return 1 if sum(lam)==0 else 0
    r=mu[0]; rest=mu[1:]
    L=len(lam); beta=[lam[i]+L-1-i for i in range(L)]; bs=set(beta); tot=0
    for b in beta:
        if b-r>=0 and (b-r) not in bs:
            nb=sorted([x for x in beta if x!=b]+[b-r],reverse=True)
            sgn=(-1)**sum(1 for x in beta if b-r<x<b)
            L2=len(nb); nl=tuple(x for x in (nb[i]-(L2-1-i) for i in range(L2)) if x>0)
            tot+=sgn*mn(nl,rest)
    return tot
def csize(mu):
    n=sum(mu); d=1
    from collections import Counter
    for part,mult in Counter(mu).items(): d*=part**mult*factorial(mult)
    return factorial(n)//d
@lru_cache(None)
def Ntup(types):  # number of tuples with product 1, divided by n!
    n=sum(types[0]) if types else 0
    if n==0: return Fraction(1)
    s=Fraction(0)
    for lam in partitions(n):
        d=mn(lam,(1,)*n); p=Fraction(1)
        for t in types: p*=mn(lam,t)
        s+=p/Fraction(d)**(len(types)-2)
    pr=1
    for t in types: pr*=csize(t)
    return s*pr/factorial(n)
def submultisets(t,m):
    # all sub-multisets of cycle type t (sorted desc tuple) with sum m; yield (sub, rest)
    from collections import Counter
    c=sorted(Counter(t).items(),reverse=True)
    def rec(i,rem):
        if i==len(c):
            if rem==0: yield ()
            return
        part,mult=c[i]
        for j in range(min(mult,rem//part)+1):
            for r in rec(i+1,rem-j*part): yield ((part,j),)+r
    for choice in rec(0,m):
        sub=[];rest=[]
        for (part,j),(p2,mult) in zip(choice,c):
            sub+= [part]*j; rest+=[part]*(mult-j)
        yield tuple(sorted(sub,reverse=True)), tuple(sorted(rest,reverse=True))
def mult_choose(t,sub):
    from collections import Counter
    ct=Counter(t); cs=Counter(sub); r=1
    for k,v in cs.items(): r*=comb(ct[k],v)
    return r
@lru_cache(None)
def Ttr(types):  # transitive tuples with product 1 / n!  (point 1 in the transitive block)
    n=sum(types[0])
    tot=Ntup(types)*1
    # subtract: orbit of 1 has size m<n. count = sum C(n-1,m-1) * T(m,sub) * N(n-m,rest) * (ways to assign cycles)
    # with normalisation by n!: tuples(n) = sum_m C(n-1,m-1) tuplesT(m) tuples(n-m);  divide by n!:
    for m in range(1,n):
        for combo in itertools.product(*[list(submultisets(t,m)) for t in types]):
            subs=tuple(c[0] for c in combo); rests=tuple(c[1] for c in combo)
            t=Ttr(subs)
            if t==0: continue
            tot-=comb(n-1,m-1)*t*Ntup(rests)
    return tot
# ---------- octahedral group ----------
I=1j
def mob(M,z):
    a,b,c,d=M
    if z=='inf': return 'inf' if c==0 else a/c
    den=c*z+d
    if abs(den)<1e-12: return 'inf'
    return (a*z+b)/den
def mul(A,B):
    a,b,c,d=A; e,f,g,h=B
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def key_pt(z):
    return 'inf' if z=='inf' else (round(z.real,6)+0.0, round(z.imag,6)+0.0)
Bpts=[0,'inf',1,I,-1,-I]
Bkeys=[key_pt(complex(z)) if z!='inf' else 'inf' for z in Bpts]
def action_key(M):
    return tuple(key_pt(mob(M,complex(z)) if z!='inf' else mob(M,'inf')) for z in Bpts)
gens=[(I,0,0,1),(1,1,-1,1)]
G={action_key((1,0,0,1)):(1,0,0,1)}
frontier=[(1,0,0,1)]
while frontier:
    nf=[]
    for M in frontier:
        for g in gens:
            P=mul(g,M); k=action_key(P)
            if k not in G: G[k]=P; nf.append(P)
    frontier=nf
assert len(G)==24, len(G)
elems=list(G.values()); keys=list(G.keys())
idx={k:i for i,k in enumerate(keys)}
def compose(i,j): return idx[action_key(mul(elems[i],elems[j]))]
e0=idx[action_key((1,0,0,1))]
def closure(gs):
    S={e0}|set(gs); ch=True
    while ch:
        ch=False
        for a in list(S):
            for b in list(S):
                c=compose(a,b)
                if c not in S: S.add(c); ch=True
    return frozenset(S)
subgroups=set()
for a in range(24):
    for b in range(24): subgroups.add(closure([a,b]))
subgroups=sorted(subgroups,key=len)
def fixedpts(M):
    a,b,c,d=M
    if abs(c)<1e-12:
        pts=['inf']
        if abs(a-d)>1e-12: pts.append(b/(d-a))
        return pts
    disc=cmath.sqrt((d-a)**2+4*b*c)
    return [((a-d)+disc)/(2*c),((a-d)-disc)/(2*c)]
def orbifold(S):
    # special points: B and fixed points of nontrivial elements
    pts={}
    for z in Bpts: pts[key_pt(complex(z)) if z!='inf' else 'inf']=(z, True)
    for i in S:
        if i==e0: continue
        for z in fixedpts(elems[i]):
            k=key_pt(z) if z!='inf' else 'inf'
            if k not in pts: pts[k]=(z, False)
    seen=set(); orbs=[]
    for k,(z,isB) in pts.items():
        if k in seen: continue
        orb=set(key_pt(mob(elems[i],z) if z!='inf' else mob(elems[i],'inf')) for i in S)
        seen|=orb
        orbs.append((k,isB,len(S)//len(orb),orb))
    return orbs
def allowed_parts(n,isB):
    # cycle lengths ebar over a cone point of order n with lifted ramification e in {1} or {1,2}
    out=[]
    for eb in range(1,2*n+1):
        g=gcd(eb,n); e=eb//g
        if e==1 or (e==2 and isB): out.append((eb,g,e))
    return out
def cyc_types(p,n,isB,k):
    # cycle types over the point, giving exactly k ramified lifted points per B point in the orbit
    al=allowed_parts(n,isB)
    res=[]
    for lam in partitions(p):
        ok=True; kk=0
        for part in lam:
            m=[x for x in al if x[0]==part]
            if not m: ok=False;break
            eb,g,e=m[0]
            if e==2: kk+=g
        if ok and kk==k: res.append(lam)
    return res
def FixS(p,S,kmap):
    orbs=orbifold(S)
    choices=[]
    for (k,isB,n,orb) in orbs:
        kk=kmap[k] if isB else 0
        choices.append(cyc_types(p,n,isB,kk))
    tot=Fraction(0)
    for combo in itertools.product(*choices):
        # drop identity points
        ts=tuple(sorted([t for t in combo if t!=(1,)*p]))
        if len(ts)<2: continue
        tot+=Ttr(ts)
    return tot/factorial(p)
def preserves(S,kmap):
    for i in S:
        ak=action_key(elems[i])
        for src,dst in zip(Bkeys,ak):
            if kmap[src]!=kmap[dst]: return False
    return True
def name(S):
    n=len(S)
    orders=[]
    for i in S:
        j=i;o=1
        while j!=e0: j=compose(j,i);o+=1
        orders.append(o)
    from collections import Counter
    return f"|S|={n} orders={dict(sorted(Counter(orders).items()))}"
def run(p,kvec):
    # kvec: k at (0,inf,1,i,-1,-i)
    kmap=dict(zip(Bkeys,kvec))
    Sigma=[S for S in subgroups if preserves(S,kmap)]
    fix={S:FixS(p,S,kmap) for S in Sigma}
    exact={}
    for S in sorted(Sigma,key=len,reverse=True):
        exact[S]=fix[S]-sum(exact[T] for T in Sigma if len(T)>len(S) and S<T)
    top=max(Sigma,key=len)
    print(f"p={p} k={kvec} Sigma {name(top)}  total Fix(1)={fix[frozenset([e0])]}")
    for S in Sigma:
        if exact[S]!=0 or len(S)>1:
            orbs=orbifold(S)
            sig=sorted([(n*(2 if isB else 1) if True else n) for (k,isB,n,o) in orbs])
            print("   ",name(S)," orbifold pts(order,isB):",sorted([(n,isB) for (k,isB,n,o) in orbs]),
                  " Fix=",fix[S]," exact=",exact[S])
    return fix,exact
if __name__=="__main__":
    p=int(sys.argv[1]); kv=tuple(int(c) for c in sys.argv[2])
    run(p,kv)
