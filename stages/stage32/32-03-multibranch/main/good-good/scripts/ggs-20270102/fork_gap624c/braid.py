# Pure-braid orbits on monodromy tuples of one ordered type tuple (degree 6, branch points labelled 0..5).
import itertools, sys
from collections import deque
n=6
def mul(p,q): return tuple(p[q[i]] for i in range(n))   # (p*q)(i)=p(q(i))
def inv(p):
    r=[0]*n
    for i,x in enumerate(p): r[x]=i
    return tuple(r)
ID=tuple(range(n))
def ctype(p):
    seen=set(); t=[]
    for i in range(n):
        if i in seen: continue
        j=i; l=0
        while j not in seen: seen.add(j); j=p[j]; l+=1
        t.append(l)
    return tuple(sorted(t,reverse=True))
perms=list(itertools.permutations(range(n)))
def of_type(nd): return [p for p in perms if ctype(p)==tuple([2]*nd+[1]*(n-2*nd))]
def transitive(gs):
    seen={0}; st=[0]
    while st:
        x=st.pop()
        for g in gs:
            y=g[x]
            if y not in seen: seen.add(y); st.append(y)
    return len(seen)==n
def tuples(nds):
    L=[of_type(k) for k in nds]
    out=[]
    # g0*g1*...*g5 = id ; enumerate first 5, last determined
    for g0 in L[0]:
        for g1 in L[1]:
            a=mul(g0,g1)
            for g2 in L[2]:
                b=mul(a,g2)
                for g3 in L[3]:
                    c=mul(b,g3)
                    for g4 in L[4]:
                        d=mul(c,g4); g5=inv(d)
                        if ctype(g5)==tuple([2]*nds[5]+[1]*(n-2*nds[5])):
                            gs=(g0,g1,g2,g3,g4,g5)
                            if transitive(gs): out.append(gs)
    return out
def conjcanon(gs):
    best=None
    for h in perms:
        hi=inv(h); t=tuple(mul(mul(h,g),hi) for g in gs)
        if best is None or t<best: best=t
    return best
def sigma(gs,i,e=1):
    gs=list(gs)
    if e==1:
        a,b=gs[i],gs[i+1]; gs[i]=mul(mul(a,b),inv(a)); gs[i+1]=a
    else:
        a,b=gs[i],gs[i+1]; gs[i]=b; gs[i+1]=mul(mul(inv(b),a),b)
    return tuple(gs)
def Aij(gs,i,j):
    # A_ij = s_{j-1} ... s_{i+1} s_i^2 s_{i+1}^-1 ... s_{j-1}^-1 (apply right to left)
    seq=[(k,-1) for k in range(j-1,i,-1)][::-1]
    t=gs
    for k in range(i+1,j)[::-1]: t=sigma(t,k,-1)
    t=sigma(sigma(t,i,1),i,1)
    for k in range(i+1,j): t=sigma(t,k,1)
    return t
if __name__=='__main__':
    nds=[int(x) for x in sys.argv[1].split(',')]
    T=tuples(nds); print('tuples',len(T))
    cls={}
    for gs in T:
        if gs in cls: continue
        c=conjcanon(gs)
        for h in perms:
            hi=inv(h); cls[tuple(mul(mul(h,g),hi) for g in gs)]=c
    reps=sorted(set(cls.values())); print('classes',len(reps))
    idx={r:k for k,r in enumerate(reps)}
    # orbits under pure braids
    seen=[-1]*len(reps); orbits=[]
    for r in reps:
        if seen[idx[r]]>=0: continue
        o=len(orbits); q=deque([r]); seen[idx[r]]=o; mem=[r]
        while q:
            x=q.popleft()
            for i in range(n):
                for j in range(i+1,n):
                    for y in (Aij(x,i,j),):
                        cy=cls[y]
                        if seen[idx[cy]]<0: seen[idx[cy]]=o; q.append(cy); mem.append(cy)
        orbits.append(mem)
    print('pure braid orbits sizes',sorted(len(o) for o in orbits))
    # group order of each orbit rep
    def grp(gs):
        G={ID}; fr=[ID]
        while fr:
            nf=[]
            for a in fr:
                for g in gs:
                    b=mul(a,g)
                    if b not in G: G.add(b); nf.append(b)
            fr=nf
        return len(G)
    print('monodromy group orders per orbit',[ (len(o),grp(o[0])) for o in orbits])
