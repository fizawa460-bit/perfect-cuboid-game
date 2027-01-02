# Independent re-implementation of the n=6 residue check (no reuse of exotic5.py)
import itertools
p=5
INF='inf'
P1=[0,1,2,3,4,INF]
lab={0:'e',INF:'e',1:'b',4:'b',2:'a',3:'a'}  # i = 2 mod 5 (2^2=4=-1)
def act(M,x):
    a,b,c,d=M
    if x==INF: return INF if c%p==0 else a*pow(c,-1,p)%p
    num=(a*x+b)%p; den=(c*x+d)%p
    if den==0: return INF
    return num*pow(den,-1,p)%p
def norm(M):
    a,b,c,d=[v%p for v in M]
    for v in (a,b,c,d):
        if v: s=pow(v,-1,p); break
    return tuple(v*s%p for v in (a,b,c,d))
G=set()
for M in itertools.product(range(p),repeat=4):
    if (M[0]*M[3]-M[1]*M[2])%p: G.add(norm(M))
G=sorted(G); assert len(G)==120
def mul(A,B):
    a,b,c,d=A; e,f,g,h=B
    return norm((a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h))
V4=[norm((1,0,0,1)),norm((-1,0,0,1)),norm((0,1,1,0)),norm((0,-1,1,0))]
for t in V4:
    assert all(lab[act(t,x)]==lab[x] for x in P1)
def octa(M): # maps label classes to label classes
    cls=[[0,INF],[1,4],[2,3]]
    return all(len({lab[act(M,x)] for x in c})==1 for c in cls)
# F25 = F5[s]/(s^2-2)
def fa(x,y): return ((x[0]+y[0])%p,(x[1]+y[1])%p)
def fs(x,y): return ((x[0]-y[0])%p,(x[1]-y[1])%p)
def fm(x,y): return ((x[0]*y[0]+2*x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)
def fi(x):
    n=(x[0]*x[0]-2*x[1]*x[1])%p; ni=pow(n,-1,p); return (x[0]*ni%p,(-x[1])*ni%p)
F25=[(a,b) for a in range(p) for b in range(p)]
def actF(M,x):
    a,b,c,d=M
    den=fa(fm((c,0),x),(d,0))
    if den==(0,0): return None
    return fm(fa(fm((a,0),x),(b,0)),fi(den))
TNsizes={}
ex=[]
for N in G:
    T=[x for x in P1 if lab[act(N,x)]==lab[x]]
    TNsizes.setdefault(len(T),0); TNsizes[len(T)]+=1
    if len(T)==3 and not octa(N): ex.append((N,T))
print('T_N size dist',TNsizes,'exotic',len(ex))
bad=0; ell_counts={}
for N,T in ex:
    ells=[]
    for t in V4:
        tn=mul(t,N)
        fixF5=[x for x in P1 if act(tn,x)==x]
        if not fixF5: ells.append(tn)
    ell_counts[len(ells)]=ell_counts.get(len(ells),0)+1
    for tn in ells:
        gs=[g for g in F25 if g[1]!=0 and actF(tn,g)==g]
        assert len(gs)==2, gs
        nonT=[x for x in P1 if x not in T]
        for ks in set(itertools.permutations([2,2,0]))|set(itertools.permutations([2,1,1])):
            k={x:2 for x in nonT}; k.update(dict(zip(T,ks)))
            assert sum(k.values())==10
            for g in gs:
                S=(0,0)
                for b in range(5):
                    if k[b]%p: S=fa(S,fm((k[b]%p,0),fi(fs(g,(b,0)))))
                if S==(0,0): bad+=1; print('PASSES residue:',N,T,ks,g)
print('elliptic tau per exotic N:',ell_counts)
print('residue solutions:',bad)
# also: what if U* point is beta itself vs beta^5 -- both covered. What if the forced 'outside' were k=2 but T_N assignment free (any k with sum 4, k<=2)?
bad2=0
for N,T in ex:
    for t in V4:
        tn=mul(t,N)
        if [x for x in P1 if act(tn,x)==x]: continue
        gs=[g for g in F25 if g[1]!=0 and actF(tn,g)==g]
        nonT=[x for x in P1 if x not in T]
        for ks in itertools.product([0,1,2],repeat=3):
            if sum(ks)!=4: continue
            k={x:2 for x in nonT}; k.update(dict(zip(T,ks)))
            for g in gs:
                S=(0,0)
                for b in range(5):
                    if k[b]%p: S=fa(S,fm((k[b]%p,0),fi(fs(g,(b,0)))))
                if S==(0,0): bad2+=1
print('with any T_N k summing 4:',bad2)
# check: non-elliptic tau*N are hyperbolic (2 distinct fixed pts in P1(F5)) with both in T_N
hyp=0; par=0; inT=0
for N,T in ex:
    for t in V4:
        tn=mul(t,N)
        fx=[x for x in P1 if act(tn,x)==x]
        if not fx: continue
        if len(fx)==1: par+=1
        elif len(fx)==2:
            hyp+=1
            if all(x in T for x in fx): inT+=1
        else: print('identity?',tn)
print('hyperbolic',hyp,'parabolic',par,'both fixed in T_N',inT)
