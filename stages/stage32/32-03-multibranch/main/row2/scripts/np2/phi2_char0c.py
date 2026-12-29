# Case D2 with b* absent: degree-2 phi, >=5 good points of Bbar (unramified, label kept), both critical values in Bbar.
import itertools, math
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'gauss_lib.py')).read())
def minors_gcd(rows,size):
    g=0
    for rs in itertools.combinations(range(len(rows)),size):
        for cs in itertools.combinations(range(len(rows[0])),size):
            g=math.gcd(g,norm_int(det([[rows[i][j] for j in cs] for i in rs])))
    return g
allp=set(); rep=[]
for good in itertools.combinations(range(6),5):
    for imgs in itertools.product(*[same_label(LAB[x]) for x in good]):
        rows=[]
        for x,y in zip(good,imgs):
            (X,Y),(u,v)=B[x],B[y]; mon=[X*X,X*Y,Y*Y]; rows.append([v*m for m in mon]+[-u*m for m in mon])
        basis=kernel(rows,6); r=6-len(basis)
        P=primes_of(minors_gcd(rows,r))
        if len(basis)==1:
            vv,cp=integral(basis[0]); P|=cp
            a,b,c,d,e,f=vv; res=(a*f-c*d)*(a*f-c*d)-(a*e-b*d)*(b*f-c*e)
            if not res.iszero():
                def Q(Pt):
                    w0,w1=Pt; al=w1*a-w0*d; be=w1*b-w0*e; ga=w1*c-w0*f; return be*be-4*al*ga
                for y0,y1 in itertools.combinations(range(6),2):
                    q0=Q(B[y0]); q1=Q(B[y1])
                    if q0.iszero() and q1.iszero(): rep.append(('CHAR0',good,imgs,y0,y1))
                    else: P|=primes_of(math.gcd(norm_int(q0),norm_int(q1)))
        else:
            for t in range(-3,4):
                v=[x+G(t)*y for x,y in zip(basis[0],basis[1])]
                a,b,c,d,e,f=v
                if not ((a*f-c*d)*(a*f-c*d)-(a*e-b*d)*(b*f-c*e)).iszero(): rep.append(('nondeg big kernel',good,imgs))
        allp|={x for x in P if isinstance(x,int)}
print(rep[:10],len(rep)); print('exceptional primes',sorted(allp))
