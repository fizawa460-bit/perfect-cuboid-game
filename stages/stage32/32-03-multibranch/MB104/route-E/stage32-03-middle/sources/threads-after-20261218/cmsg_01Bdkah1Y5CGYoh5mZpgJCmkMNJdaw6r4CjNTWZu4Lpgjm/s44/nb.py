import itertools, sys
from collections import Counter
exec(open('ovl.py').read().split("nu=[int")[0])
nu=[int(x) for x in sys.argv[1:]]; n=sum(nu); phi=1; t=len(nu)-1
P=[0]*n;s=0;cyc=[0]*n
for k,L in enumerate(nu):
    for j in range(L): P[s+j]=s+(j+1)%L; cyc[s+j]=k
    s+=L
P=tuple(P)
invs=[p for p in itertools.permutations(range(n)) if all(p[p[i]]==i for i in range(n)) and sum(p[i]==i for i in range(n))==1]
def fix(p): return [i for i in range(n) if p[i]==i][0]
def isTinv(z): return all(z[z[i]]==i for i in range(n)) and sum(z[i]!=i for i in range(n))==2*t
def adecomp(x1,x2,z):
    # count (T1,T2): T1 diagonals wrt x1 (matching on x1-2cycles, avoid f1), T2 wrt x2, prod T1 * prod T2 = z, |T1|+|T2|=t
    # brute: enumerate T1 as set of transpositions joining distinct x1-cycles forming matching
    pass
# use direct: A-type = (X1,X2,choice) with x1 = X1 y1 etc. Build map from (x1,x2) -> a count via A enumeration
from collections import defaultdict
acount=defaultdict(int)
I=tuple(range(n))
def tp(u,v):
    p=list(range(n)); p[u]=v;p[v]=u; return tuple(p)
for X1 in itertools.permutations(range(n)):
    if not ok(X1,phi): continue
    X2=comp(inv(X1),P)
    if not ok(X2,phi): continue
    c1=[c for c in cycles(X1) if len(c)==4]; c2=[c for c in cycles(X2) if len(c)==4]
    if len(c1)+len(c2)!=t or not trans([X1,X2],n): continue
    d1=[[(c[0],c[2]),(c[1],c[3])] for c in c1]; d2=[[(c[0],c[2]),(c[1],c[3])] for c in c2]
    for ch in itertools.product((0,1),repeat=t):
        y1=I
        for i in range(len(d1)): y1=comp(y1,tp(*d1[i][ch[i]]))
        y2=I
        for i in range(len(d2)): y2=comp(y2,tp(*d2[i][ch[len(d1)+i]]))
        x1=comp(X1,y1); x2=comp(y2,X2)
        acount[(x1,x2)]+=1
ovl=0; slack=0; tin=0; ovpairs=[]
for (x1,x2),a in acount.items():
    z=comp(comp(x1,P),x2)
    if cyc[fix(x1)]==cyc[fix(x2)]: continue
    if not isTinv(z): ovl+=a; ovpairs.append((x1,x2,a))
tinv=0
for x1 in invs:
    f1=fix(x1)
    for x2 in invs:
        f2=fix(x2)
        if cyc[f1]==cyc[f2]: continue
        z=comp(comp(x1,P),x2)
        if isTinv(z) and trans([x1,z,x2],n):
            tinv+=1; slack+=2**t-acount.get((x1,x2),0)
print(nu,"overlap weight",ovl,"slack",slack,"D(diff)",tinv,"A*2^t?",sum(a for (k,a) in acount.items()))
# neighbors: move fixed point of x1: conj by (f1 w)
st=Counter()
for (x1,x2,a) in ovpairs:
    f1=fix(x1); f2=fix(x2); found=0
    for w in range(n):
        if w==f1: continue
        s1=tp(f1,w); x1p=comp(comp(s1,x1),s1)
        z=comp(comp(x1p,P),x2)
        if isTinv(z) and trans([x1p,z,x2],n): found+=1
    for w in range(n):
        if w==f2: continue
        s2=tp(f2,w); x2p=comp(comp(s2,x2),s2)
        z=comp(comp(x1,P),x2p)
        if isTinv(z) and trans([x1,z,x2p],n): found+=1
    st[found]+=1
print("overlap pairs by number of fixed-point-move neighbors in D:",sorted(st.items()))
