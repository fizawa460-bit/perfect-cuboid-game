# (V4,V4) with two rows of O having all three products of finite order (nonzero entries): rows from the F6 list.
# Enumerate sign/permutation choices with r1 . r2 = 0, build O (r3 = r1 x r2), and compute |Gamma| (closure, cap).
import math, itertools, cmath
phi=math.cos(math.pi/5)**2; psi=math.cos(2*math.pi/5)**2
base=[(0.5,0.25,0.25),(phi,0.25,psi)]
rows=set()
for b in base:
    for perm in itertools.permutations(b):
        for sg in itertools.product([1,-1],repeat=3):
            rows.add(tuple(round(s*math.sqrt(x),12) for s,x in zip(sg,perm)))
rows=sorted(rows)
def rot_pi(u):
    return [[2*u[i]*u[j]-(1 if i==j else 0) for j in range(3)] for i in range(3)]
def mul(A,B): return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def key(A): return tuple(round(x.real,5)+1j*round(x.imag,5) if isinstance(x,complex) else round(x,5) for r in A for x in r)
def closure(gens,cap=200):
    I=[[1 if i==j else 0 for j in range(3)] for i in range(3)]
    seen={key(I)}; fr=[I]
    while fr:
        nf=[]
        for A in fr:
            for g in gens:
                B=mul(A,g); k=key(B)
                if k not in seen:
                    seen.add(k); nf.append(B)
                    if len(seen)>cap: return None
        fr=nf
    return len(seen)
res={}
for r1 in rows:
    for r2 in rows:
        if abs(sum(a*b for a,b in zip(r1,r2)))>1e-9: continue
        r3=(r1[1]*r2[2]-r1[2]*r2[1], r1[2]*r2[0]-r1[0]*r2[2], r1[0]*r2[1]-r1[1]*r2[0])
        O=[r1,r2,r3]
        cols=[[O[i][j] for i in range(3)] for j in range(3)]
        gens=[rot_pi(e) for e in [(1,0,0),(0,1,0),(0,0,1)]]+[rot_pi(c) for c in cols]
        n=closure(gens)
        P3=tuple(round(x*x,4) for x in r3)
        kk=(tuple(round(x*x,4) for x in r1),tuple(round(x*x,4) for x in r2),P3)
        res.setdefault(n,set()).add(kk)
for n,s in res.items(): print('group order',n if n else '>200','configs (squared rows)',len(s), sorted(s)[:4])
