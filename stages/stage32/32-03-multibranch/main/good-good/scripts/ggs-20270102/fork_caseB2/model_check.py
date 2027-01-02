# Sanity checks (numeric): (1) case-(A) model b = nu^-2/z: the pairs (sigma_i b)^2 satisfy relations
# (so Theorem F's hypothesis fails, consistent with |X| = 2n+4 unbounded there).
# (2) a generic involution b: no relation among short words (numerically), i.e. hypothesis of Theorem F plausible.
import cmath, random, itertools
def mm(A,B): return [[A[0][0]*B[0][0]+A[0][1]*B[1][0], A[0][0]*B[0][1]+A[0][1]*B[1][1]],[A[1][0]*B[0][0]+A[1][1]*B[1][0], A[1][0]*B[0][1]+A[1][1]*B[1][1]]]
def norm(A):
    d = cmath.sqrt(A[0][0]*A[1][1]-A[0][1]*A[1][0]); return [[x/d for x in r] for r in A]
def isid(A, tol=1e-9):
    A = norm(A); return abs(A[0][1])<tol and abs(A[1][0])<tol and abs(A[0][0]-A[1][1])<tol
s1 = [[0,1],[1,0]]; s2 = [[-1,0],[0,1]]; s3 = [[0,-1],[1,0]]
sig = {1:s1,2:s2,3:s3}
def sq(i,b): g = mm(sig[i],b); return mm(g,g)
def inv(A): return [[A[1][1],-A[0][1]],[-A[1][0],A[0][0]]]
def shortest_relation(u, v, L):
    gens = {'u':u,'U':inv(u),'v':v,'V':inv(v)}
    for k in range(1, L+1):
        for w in itertools.product('uUvV', repeat=k):
            if any((a+c) in ('uU','Uu','vV','Vv') for a,c in zip(w,w[1:])): continue
            M = [[1,0],[0,1]]
            for c in w: M = mm(M, gens[c])
            if isid(M): return ''.join(w)
    return None
nu = 1.3*cmath.exp(0.7j)
bA = [[0, nu**-2],[1,0]]
for (i,j) in [(1,2),(1,3),(2,3)]:
    print('model (A): pair', (i,j), 'shortest relation:', shortest_relation(sq(i,bA), sq(j,bA), 4))
random.seed(1)
a, be, ga = [complex(random.gauss(0,1), random.gauss(0,1)) for _ in range(3)]
bG = [[a, be],[ga, -a]]
for (i,j) in [(1,2),(1,3),(2,3)]:
    print('generic b: pair', (i,j), 'shortest relation up to length 6:', shortest_relation(sq(i,bG), sq(j,bG), 6))
