# Row2 n=p+2 W-W, case D2 of ../../W-WW-NP2.md (common main point; leg2's degree-2 side point sits at leg1's side point).
# The local count forces a degree-2 map phi = g o F1'^{-1} over F_pbar with
#   m=1: phi(b*) = N(b*) (N in V4, b* not critical), both critical values in Bbar minus {N b*},
#        and >= 4 of the other 5 points x of Bbar good (x not critical, phi(x) in Bbar with the same label);
#   m=2: b* critical with critical value N(b*), all 5 other points good.
# We solve the linear conditions exactly over Q(i) and collect every prime p where a solution mod p could exist
# (rank drops, critical values meeting Bbar). Output: the exceptional primes (expected [2, 5]).
import itertools, math, sys
sys.setrecursionlimit(10000)
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'gauss_lib.py')).read())
def minors_gcd(rows, size):
    g=0
    ncol=len(rows[0])
    for rs in itertools.combinations(range(len(rows)),size):
        for cs in itertools.combinations(range(ncol),size):
            M=[[rows[i][j] for j in cs] for i in rs]
            g=math.gcd(g,norm_int(det(M)))
    return g
report=[]; allp=set()
# ---- m=1 ----
for bs in range(6):
  for k in range(4):
    Nb=V4(k,B[bs]); nbi=idx(Nb)
    others=[x for x in range(6) if x!=bs]
    for good in itertools.combinations(others,4):
      for imgs in itertools.product(*[same_label(LAB[x]) for x in good]):
        conds=[(B[bs],Nb)]+[(B[x],B[y]) for x,y in zip(good,imgs)]
        rows=[]
        for (X,Y),(u,v) in conds:
            mon=[X*X,X*Y,Y*Y]; rows.append([v*m for m in mon]+[-u*m for m in mon])
        basis=kernel(rows,6)
        r=6-len(basis)
        g=minors_gcd(rows,r)            # primes where the rank drops further
        P=primes_of(g); tag=None
        if len(basis)==1:
            vv,cp=integral(basis[0]); P|=cp
            a,b,c,d,e,f=vv
            res=(a*f-c*d)*(a*f-c*d)-(a*e-b*d)*(b*f-c*e)
            if res.iszero(): tag='degenerate-unique'
            else:
                def Q(Pt):
                    w0,w1=Pt; al=w1*a-w0*d; be=w1*b-w0*e; ga=w1*c-w0*f; return be*be-4*al*ga
                for y0,y1 in itertools.combinations([j for j in range(6) if j!=nbi],2):
                    q0=Q(B[y0]); q1=Q(B[y1])
                    if q0.iszero() and q1.iszero(): report.append(('M1 CHAR0 SOLUTION',bs,k,good,imgs)); 
                    else: P|=primes_of(math.gcd(norm_int(q0),norm_int(q1)))
        else:
            # kernel of dim>=2: check it is exactly the degenerate family (Mobius times a linear form)
            tag='dim%d'%len(basis)
            # test: every kernel vector has res=0  (check a few combinations)
            okdeg=True
            for t in range(-3,4):
                v=[x+G(t)*y for x,y in zip(basis[0],basis[1])] if len(basis)>1 else basis[0]
                a,b,c,d,e,f=v; res=(a*f-c*d)*(a*f-c*d)-(a*e-b*d)*(b*f-c*e)
                if not res.iszero(): okdeg=False
            if not okdeg: report.append(('M1 nondegenerate in big kernel',bs,k,good,imgs,len(basis)))
        allp|={x for x in P if isinstance(x,int)}
        if any(not isinstance(x,int) for x in P): report.append(('bigprime',P))
# ---- m=2 ----
for bs in range(6):
  for k in range(4):
    Nb=V4(k,B[bs]); Ainv=mobius_to0(B[bs]); Binv=mobius_to0(Nb)
    others=[x for x in range(6) if x!=bs]
    for imgs in itertools.product(*[same_label(LAB[x]) for x in others]):
        rows=[]
        for x,y in zip(others,imgs):
            U,W=Ainv(B[x]); V0,V1=Binv(B[y])
            rows.append([V0*U*U, V0*U*W, V0*W*W, -V1*U*U])
        basis=kernel(rows,4); r=4-len(basis)
        P=primes_of(minors_gcd(rows,r)) if r>0 else set()
        # char-0 solutions: genuine iff some kernel vector has scale!=0 and f!=0 (psi of degree 2)
        for v in basis:
            if not v[3].iszero():
                d,e,f,s=[x/v[3] for x in v]
                if not f.iszero():
                    report.append(('M2 CHAR0 genuine?',bs,k,imgs,'f',f,'kerdim',len(basis)))
                    P|=primes_of(norm_int(f))
        allp|={x for x in P if isinstance(x,int)}
print('\n'.join(map(str,report[:30]))); print('reports',len(report))
print('all exceptional primes:',sorted(allp))
