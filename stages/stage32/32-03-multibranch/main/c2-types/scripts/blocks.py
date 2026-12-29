import sys, itertools
def blocks(gens,n):
    # find all nontrivial block systems: for each pair (0,x) compute minimal block containing them
    res=set()
    for x in range(1,n):
        # union-find closure
        par=list(range(n))
        def f(a):
            while par[a]!=a: par[a]=par[par[a]]; a=par[a]
            return a
        def u(a,b):
            a,b=f(a),f(b)
            if a!=b: par[a]=b; return True
            return False
        u(0,x); changed=True
        while changed:
            changed=False
            for g in gens:
                for a in range(n):
                    for b in range(n):
                        if f(a)==f(b) and f(g[a])!=f(g[b]): u(g[a],g[b]); changed=True
        cl={}
        for a in range(n): cl.setdefault(f(a),[]).append(a)
        sz=len(cl[f(0)])
        if sz<n: res.add(sz)
    return sorted(res)
if __name__=="__main__":
  for fn in sys.argv[1:]:
     out=[]
     for line in open(fn):
         if not line.startswith('T'): continue
         g=[[int(c) for c in w] for w in line.split()[1:]]
         n=len(g[0]); out.append(tuple(blocks(g,n)))
     print(fn,out)
