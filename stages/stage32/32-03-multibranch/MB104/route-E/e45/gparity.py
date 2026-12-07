# E45 G-parity system: W points carry (P1,P2)=(f1(w),f2(w)) in E[2]^2, E[2]=Z[i]/2.
# For every (al,be) in (Z[i]/2)^2 and every P in E[2]:
#   #{w : al*P1+be*P2 = P} == N(al)*n1 + N(be)*n2 (mod 2)
import itertools
R=[(0,0),(1,0),(0,1),(1,1)]            # a+bi mod 2 : 0,1,i,1+i
def mul(x,y): a,b=x;c,d=y; return ((a*c-b*d)%2,(a*d+b*c)%2)
def add(x,y): return ((x[0]+y[0])%2,(x[1]+y[1])%2)
def N(x): return (x[0]*x[0]+x[1]*x[1])%2
O,A,B,C=(0,0),(1,1),(1,0),(0,1)       # A=1+i spans E[1+i]; B,C swapped by [i]
name={O:'O',A:'A',B:'B',C:'C'}
cos={O:0,A:0,B:1,C:1}                   # coset of E[1+i]: 0 = label chi' (x=+-1), 1 = chi'' (x=+-i)
cells=[(p,q) for p in R for q in R]
def ok(x,n1,n2):
    for al in R:
        for be in R:
            for P in R:
                s=sum(x[k] for k,(p,q) in enumerate(cells) if add(mul(al,p),mul(be,q))==P)
                if (s-(N(al)*n1+N(be)*n2))%2: return False
    return True
def lemmaP(x,n1,n2):
    for P in R:
        if (sum(x[k] for k,(p,q) in enumerate(cells) if p==P)-n1)%2: return False
        if (sum(x[k] for k,(p,q) in enumerate(cells) if q==P)-n2)%2: return False
    return True
matched=[k for k,(p,q) in enumerate(cells) if cos[p]==cos[q]]
mism=[k for k,(p,q) in enumerate(cells) if cos[p]!=cos[q]]
print('== delta=2: all W matched')
for n1,n2 in [(0,0),(0,1),(1,0),(1,1)]:
    nP=nG=0
    for bits in itertools.product([0,1],repeat=len(matched)):
        x=[0]*16
        for k,b in zip(matched,bits): x[k]=b
        if lemmaP(x,n1,n2): nP+=1
        if ok(x,n1,n2): nG+=1
    print(f' n1,n2 mod2={n1},{n2}: LemmaP-parity configs {nP}, G-parity configs {nG}')
print('== (1,1) delta=4 elliptic: matched (mod 2 free) + exactly two mismatched h-points')
for n1,n2 in [(0,0),(1,1)]:
    surv=set(); tot=set()
    for h1,h2 in itertools.combinations_with_replacement(mism,2):
        for bits in itertools.product([0,1],repeat=len(matched)):
            x=[0]*16
            for k,b in zip(matched,bits): x[k]=b
            x[h1]^=1; x[h2]^=1
            key=(name[cells[h1][0]]+name[cells[h1][1]],name[cells[h2][0]]+name[cells[h2][1]])
            if lemmaP(x,n1,n2): tot.add(key)
            if ok(x,n1,n2) : surv.add(key)
    print(f' n mod2={n1}: h-pairs allowed by LemmaP {len(tot)}, by G-parity {len(surv)}')
    print('   G-allowed:',sorted(surv))
