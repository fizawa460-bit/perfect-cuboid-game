"""VERIFY-V2: brute-force Hurwitz count (number of legs over C) for p=5 types, by permutation tuples in S_5.
Leg type (k_0,k_inf; k_1,k_i,k_-1,k_-i): monodromy at a point with k double points = product of k disjoint transpositions.
count = #{(g_0,g_1,g_i,g_-1,g_-i,g_inf): product = 1, transitive} / 5!  (transitive + transposition => S_5, trivial centralizer)"""
import itertools
n = 5
perms = list(itertools.permutations(range(n)))
def ctype(p):
    seen=[0]*n; t=[]
    for i in range(n):
        if not seen[i]:
            l=0;j=i
            while not seen[j]: seen[j]=1;j=p[j];l+=1
            t.append(l)
    return tuple(sorted(t,reverse=True))
def comp(a,b):  # a then b
    return tuple(b[a[i]] for i in range(n))
def inv(a):
    r=[0]*n
    for i,x in enumerate(a): r[x]=i
    return tuple(r)
cls = {}
for p in perms: cls.setdefault(ctype(p), []).append(p)
def klass(k): return cls[tuple([2]*k + [1]*(n-2*k))]
def transitive(gs):
    seen={0}; st=[0]
    while st:
        x=st.pop()
        for g in gs:
            y=g[x]
            if y not in seen: seen.add(y); st.append(y)
    return len(seen)==n
def count(ks):
    k0,kinf,k1,ki,km1,kmi = ks
    total=0
    target = tuple([2]*kinf + [1]*(n-2*kinf))
    for g0 in klass(k0):
        for g1 in klass(k1):
            a=comp(g0,g1)
            for gi in klass(ki):
                b=comp(a,gi)
                for gm1 in klass(km1):
                    c=comp(b,gm1)
                    for gmi in klass(kmi):
                        d=comp(c,gmi)
                        ginf=inv(d)
                        if ctype(ginf)==target and transitive([g0,g1,gi,gm1,gmi]):
                            total+=1
    return total, total/120
for ks in [(2,2,0,0,2,2),(2,2,0,1,1,2),(2,2,0,1,2,1),(2,2,0,2,0,2),(2,2,1,1,1,1)]:
    print(ks, count(ks))
