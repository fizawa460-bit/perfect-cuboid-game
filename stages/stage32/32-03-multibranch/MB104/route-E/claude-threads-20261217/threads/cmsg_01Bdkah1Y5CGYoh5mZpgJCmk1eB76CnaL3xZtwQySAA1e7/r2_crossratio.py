# cross-ratios of ordered 4-tuples of distinct points of B={0,inf,1,-1,i,-i} (Gaussian), and primes p for which two distinct ones coincide mod a prime above p
import itertools, sympy as sp
I=sp.I
B=[(0,1),(1,0),(1,1),(-1,1),(I,1),(-I,1)]
det=lambda a,b: sp.expand(a[0]*b[1]-a[1]*b[0])
S=set()
for q in itertools.permutations(B,4):
    a,b,c,d=q
    S.add(sp.nsimplify(sp.simplify(det(a,c)*det(b,d)/(det(a,d)*det(b,c)))))
S=sorted(S,key=str); print(len(S),S)
bad=set()
for s,t in itertools.combinations(S,2):
    n=sp.simplify((s-t)*sp.conjugate(s-t))
    n=sp.Rational(n)
    for x in (n.p,n.q):
        bad|=set(sp.factorint(abs(x)).keys())
print('primes where two distinct cross-ratios can coincide:',sorted(bad))
