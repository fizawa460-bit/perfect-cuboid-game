# geometric monodromy of the pure braid group on one Hurwitz orbit: primitive? contains A_N (Jordan)?
import sys, random, math
import os
HERE=os.path.dirname(os.path.abspath(__file__))
def perms(n, t):
    # rerun twist.run internals but return the permutations
    src = open(os.path.join(HERE,'twist.py')).read()
    src = src.replace("    res={}\n", "    return len(L),[[X[canon(word(t,w))] for t in L] for w in gens]\n    res={}\n",1)
    ns = {}
    exec(compile(src, 'tw', 'exec'), ns)
    return ns['run'](n, t)
def mul(a,b): return [b[x] for x in a]
def cycles(p):
    seen=[0]*len(p);cs=[]
    for i in range(len(p)):
        if seen[i]: continue
        j=i;c=0
        while not seen[j]: seen[j]=1;j=p[j];c+=1
        cs.append(c)
    return cs
def primitive(N, gens):
    for x in range(1, N):
        # minimal block containing 0 and x via union-find closure
        par=list(range(N))
        def f(a):
            while par[a]!=a: par[a]=par[par[a]]; a=par[a]
            return a
        def u(a,b):
            a,b=f(a),f(b)
            if a!=b: par[a]=b; return True
            return False
        u(0,x); pend=[(0,x)]
        while pend:
            a,b=pend.pop()
            for g in gens:
                if u(g[a],g[b]): pend.append((g[a],g[b]))
        if len({f(i) for i in range(N)})>1: return False
    return True
def isprime(p): return p>1 and all(p%d for d in range(2,int(p**.5)+1))
def jordan(N, gens, tries=4000):
    random.seed(3); g=list(range(N))
    for _ in range(tries):
        g=mul(g, random.choice(gens))
        cs=cycles(g)
        for p in set(cs):
            if isprime(p) and p<=N-3 and cs.count(p)==1 and all(c%p for c in cs if c!=p):
                return p
    return None
if __name__=='__main__':
    n=int(sys.argv[1])
    for spec in sys.argv[2:]:
        t=tuple(int(c) for c in spec)
        N,gs=perms(n,t)
        pr=primitive(N,gs); jp=jordan(N,gs) if pr else None
        print(n,spec,'N',N,'primitive',pr,'jordan p',jp,'=> contains A_N' if (pr and jp) else '')
