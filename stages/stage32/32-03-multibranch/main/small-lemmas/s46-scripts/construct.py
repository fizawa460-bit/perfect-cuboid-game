# Explicit construction of quotient covers h for S43 existence: for every odd prime p,
# a,c even <= m, a+c+2r=2m, build (s_inf, s0, s2, sm2) with s_inf∘s0∘s2∘sm2 = id, transitive,
# types (2^m,1),(2^r,1^{p-2r}),(4^{a/2},2^{m-a},1),(4^{c/2},2^{m-c},1).
import sys
def compose(a,b): return {x:a[b[x]] for x in b}          # (a∘b)(x)=a(b(x))
def inv(a): return {v:k for k,v in a.items()}
def cycles(a):
    seen=set();out=[]
    for x in a:
        if x in seen: continue
        c=[];y=x
        while y not in seen: seen.add(y);c.append(y);y=a[y]
        out.append(c)
    return out
def ctype(a): return sorted((len(c) for c in cycles(a)),reverse=True)
def from_cycles(cs):
    s={}
    for c in cs:
        for i,x in enumerate(c): s[x]=c[(i+1)%len(c)]
    return s
def transitive(gens,pts):
    pts=list(pts);seen={pts[0]};st=[pts[0]]
    while st:
        x=st.pop()
        for g in gens:
            for y in (g[x],):
                if y not in seen: seen.add(y);st.append(y)
    return len(seen)==len(pts)
def T(n,parts): return sorted(parts+[1]*(n-sum(parts)),reverse=True)

def dessin_Mprime(m,g):
    """white = s_m2 rotation, black = s_inf (involution). returns (s_inf, s_m2) on dessin edges."""
    t=m-2*g-1; assert t>=0
    E=[];blk=[];rot={}
    def new(name): E.append(name);return name
    def medge(X,Y,name):            # M'-edge = black deg-2 vertex with dessin edges (X,name),(Y,name)
        e1=new((name,0));e2=new((name,1));blk.append((e1,e2));return e1,e2
    if g==0:
        # path u - S1..S_{m-1} - w' : M' edges P_0..P_{m-1}
        ends=[medge(None,None,('P',j)) for j in range(m)]
        d=new('dangle')
        rot['u']=[ends[0][0],d]
        for j in range(1,m): rot[('S',j)]=[ends[j-1][1],ends[j][0]]
        rot['w']=[ends[m-1][1]]
    else:
        eu=medge(0,0,'Eu'); d=new('dangle')
        rot['u']=[eu[0],d]
        loops=[medge(0,0,('L',i)) for i in range(1,g+1)]
        Ei=[medge(0,0,('E',i)) for i in range(1,g)]
        P=[medge(0,0,('P',j)) for j in range(t+1)]
        for i in range(1,g+1):
            prev = eu[1] if i==1 else Ei[i-2][1]
            nxt = Ei[i-1][0] if i<g else P[0][0]
            La,Lb=loops[i-1]
            rot[('V',i)]=[prev,La,nxt,Lb]
        for j in range(1,t+1): rot[('S',j)]=[P[j-1][1],P[j][0]]
        rot['w']=[P[t][1]]
    sinf={e:e for e in E}
    for e1,e2 in blk: sinf[e1]=e2;sinf[e2]=e1
    sm2=from_cycles(list(rot.values()))
    assert set(sm2)==set(E)
    return sinf,sm2

def tree_factor(L,y,z,w):
    """plane tree: whites in a path, return (s0,s2) on range(L) with s0∘s2 an L-cycle,
    s0 involution, s2 type (4^y,2^z,1^w)."""
    degs=[1]*w+[4]*y+[2]*z
    k=len(degs);E=[];rot=[];blk=[]
    links=[]
    for j in range(k-1):
        e1=len(E);E.append(e1);e2=len(E);E.append(e2);blk.append((e1,e2));links.append((e1,e2))
    for j in range(k):
        r=[]
        if j>0: r.append(links[j-1][1])
        if j<k-1: r.append(links[j][0])
        while len(r)<degs[j]: e=len(E);E.append(e);r.append(e)
        if len(r)>degs[j]: return None
        rot.append(r)
    assert len(E)==L,(len(E),L)
    s0={e:e for e in E}
    for e1,e2 in blk: s0[e1]=e2;s0[e2]=e1
    s2=from_cycles(rot)
    P=compose(s0,s2)
    if len(cycles(P))!=1: return None
    return s0,s2,P

def build(p,a,c,r,swap=False):
    m=(p-1)//2; al=a//2; ga=c//2
    if a==m and c==m:     # affine construction, p = 1 mod 4 (m even)
        assert p%4==1 and r==0
        ii=[x for x in range(p) if (x*x+1)%p==0][0]
        sinf={x:(-x)%p for x in range(p)}; s0={x:x for x in range(p)}
        s2={x:(ii*x+1)%p for x in range(p)}
        sm2=inv(compose(sinf,compose(s0,s2)))
        return sinf,s0,s2,sm2
    if c==m:              # swap roles of 2 and -2
        sinf,s0,A,B=build(p,c,a,r,swap=True)   # A has type of 'a'(=c here) ... returns s_inf∘s0∘A∘B=id, A~(4^{c/2}...)?
        # here A has type (4^{c'/2}) with c'=a(original c)... careful: build(p,a',c') gives s2~a', sm2~c'
        # with a'=c, c'=a: A~c, B~a. Want s2~a, sm2~c: s_inf s0 A B = s_inf s0 B (B^-1 A B)
        return sinf,s0,B,compose(inv(B),compose(A,B))
    sinf,sm2=dessin_Mprime(m,ga)
    Pi=compose(inv(sinf),inv(sm2))   # s_inf∘Pi∘sm2 = id
    cs=cycles(Pi)
    Ls=sorted([len(x) for x in cs])
    odd=[x for x in cs if len(x)%2]
    assert len(odd)==1,Ls
    # distribute 4-cycles
    need=al; plan=[]
    for C in cs:
        L=len(C); w=L%2; y=min(need,(L-w)//4); need-=y
        z=(L-4*y-w)//2; plan.append((C,y,z,w))
    assert need==0,("floor sum too small",p,a,c,r,Ls)
    s0={};s2={}
    for C,y,z,w in plan:
        L=len(C); res=tree_factor(L,y,z,w); assert res is not None
        t0,t2,P=res
        # relabel P-cycle onto C: Pi(C[i])=C[i+1]
        pc=cycles(P)[0]; phi={pc[i]:C[i] for i in range(L)}
        # check orientation: Pi maps C[i]->C[i+1]; need P maps pc[i]->pc[i+1] (true by cycles())
        for x in range(L): s0[phi[x]]=phi[t0[x]]; s2[phi[x]]=phi[t2[x]]
    assert compose(s0,s2)==Pi
    return sinf,s0,s2,sm2

def check(p,a,c,r):
    m=(p-1)//2
    sinf,s0,s2,sm2=build(p,a,c,r)
    pts=list(sinf)
    ident=compose(sinf,compose(s0,compose(s2,sm2)))
    ok = all(ident[x]==x for x in pts) and len(pts)==p
    ok&= ctype(sinf)==T(p,[2]*m)
    ok&= ctype(s0)==T(p,[2]*r)
    ok&= ctype(s2)==T(p,[4]*(a//2)+[2]*(m-a))
    ok&= ctype(sm2)==T(p,[4]*(c//2)+[2]*(m-c))
    ok&= transitive([sinf,s0,s2,sm2],pts)
    ram=sum(p-len(cycles(s)) for s in (sinf,s0,s2,sm2))
    ok&= ram==2*p-2
    return ok
def isprime(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
if __name__=='__main__':
    P=int(sys.argv[1]); tot=0;bad=[]
    for p in range(5,P+1,2):
        if not isprime(p): continue
        m=(p-1)//2
        for a in range(0,m+1,2):
            for c in range(0,m+1,2):
                if (2*m-a-c)%2 or 2*m-a-c<0: continue
                r=(2*m-a-c)//2
                tot+=1
                if not check(p,a,c,r): bad.append((p,a,c,r))
    print("cases",tot,"bad",bad)
