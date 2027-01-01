# 独立の再計算: n=6 行3・4 p=5 の変わり種 N で留数条件 Σ k_b/(γ−b)=0 が起きないか
import itertools
p=5
# F25 = F5[t]/(t^2-2): (a,b) = a+bt
def add(x,y): return ((x[0]+y[0])%p,(x[1]+y[1])%p)
def sub(x,y): return ((x[0]-y[0])%p,(x[1]-y[1])%p)
def mul(x,y): return ((x[0]*y[0]+2*x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)
def inv(x):
    for a in range(p):
        for b in range(p):
            if mul(x,(a,b))==(1,0): return (a,b)
    raise ZeroDivisionError
INF='inf'
pts=[0,1,2,3,4,INF]
lab={0:'a',INF:'a',1:'b',4:'b',2:'c',3:'c'}
def mob(M,z):
    a,b,c,d=M
    if z==INF: return INF if c%p==0 else a*pow(c,p-2,p)%p
    den=(c*z+d)%p
    if den==0: return INF
    return (a*z+b)*pow(den,p-2,p)%p
mats=set(); reps=[]
for a,b,c,d in itertools.product(range(p),repeat=4):
    if (a*d-b*c)%p==0: continue
    key=tuple(mob((a,b,c,d),z) for z in pts)
    if key not in mats: mats.add(key); reps.append((a,b,c,d))
print('PGL2(F5)',len(reps))
V4=[(1,0,0,1),(4,0,0,1),(0,1,1,0),(0,4,1,0)]  # z,-z,1/z,-1/z
def comp(A,B): # A∘B
    a,b,c,d=A; e,f,g,h=B
    return ((a*e+b*g)%p,(a*f+b*h)%p,(c*e+d*g)%p,(c*f+d*h)%p)
def fixed25(M):
    a,b,c,d=M; out=[]
    for x in range(p):
        for y in range(p):
            z=(x,y)
            # c z^2 + (d-a) z - b = 0
            v=add(add(mul((c%p,0),mul(z,z)),mul(((d-a)%p,0),z)),((-b)%p,0))
            if v==(0,0): out.append(z)
    return out
nex=0; npass=0
for N in reps:
    T=[b for b in pts if lab[mob(N,b)]==lab[b]]
    if len(T)!=3: continue
    nex+=1
    ell=[t for t in V4 if all(mob(comp(t,N),z)!=z for z in pts)]
    assert len(ell)==1, (N,ell)
    tN=comp(ell[0],N)
    fx=[z for z in fixed25(tN) if z[1]!=0]
    assert len(fx)==2
    outside=[b for b in pts if b not in T]
    for gam in fx:
        for ks in set(itertools.permutations([2,2,0]))|set(itertools.permutations([2,1,1])):
            k={b:2 for b in outside}
            for b,kk in zip(T,ks): k[b]=kk
            s=(0,0)
            for b in range(p):
                if k[b]: s=add(s,mul((k[b],0),inv(sub(gam,(b,0)))))
            if s==(0,0): npass+=1; print('PASS', N, T, gam, k)
print('exotic',nex,'passing',npass)
