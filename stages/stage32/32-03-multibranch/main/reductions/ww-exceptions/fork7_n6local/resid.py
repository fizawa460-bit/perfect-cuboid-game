# Residue test: eta = P(z)/(z-g)^2 dz, P = prod_{b in F5}(z-b)^{k_b}; need P'(g)=0 <=> sum k_b/(g-b)=0, g in F25\F5 fixed pt of tau0 N.
import itertools
exec(open('exotic5.py').read().split("print('exotic'")[0])
p=5
# F25 = F5[t]/(t^2-2): elements (a,b)=a+b t
def add(x,y): return ((x[0]+y[0])%p,(x[1]+y[1])%p)
def sub(x,y): return ((x[0]-y[0])%p,(x[1]-y[1])%p)
def mulf(x,y): return ((x[0]*y[0]+2*x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)
def inv(x):
    n=(x[0]*x[0]-2*x[1]*x[1])%p; ni=pow(n,-1,p)
    return (x[0]*ni%p,(-x[1])*ni%p)
F25=[(a,b) for a in range(p) for b in range(p)]
def apf(M,x):
    a,b,c,d=M
    num=add(mulf((a,0),x),(b,0)); den=add(mulf((c,0),x),(d,0))
    if den==(0,0): return None
    return mulf(num,inv(den))
res={}
for M,T in ex:
    t0=[t for t in V4 if not fix(mul(t,M))]
    assert len(t0)==1; t0=t0[0]; TN=mul(t0,M)
    gs=[g for g in F25 if g[1]!=0 and apf(TN,g)==g]
    assert len(gs)==2
    nonT=[x for x in B if x not in T]
    sols=[]
    for ks in set(itertools.permutations([2,2,0]))|set(itertools.permutations([2,1,1])):
        k={x:2 for x in nonT}; k.update(dict(zip(T,ks)))
        for g in gs:
            S=(0,0)
            for b in range(p):
                if k[b]%p: S=add(S,mulf((k[b]%p,0),inv(sub(g,(b,0)))))
            if S==(0,0): sols.append((ks,g))
    res[M]=(T,t0,gs,sols)
n_ok=sum(1 for v in res.values() if v[3])
print('exotic N:',len(res),' with some k-pattern passing residue test:',n_ok)
for M,(T,t0,gs,sols) in list(res.items())[:5]: print(M,T,t0,gs,sols)
