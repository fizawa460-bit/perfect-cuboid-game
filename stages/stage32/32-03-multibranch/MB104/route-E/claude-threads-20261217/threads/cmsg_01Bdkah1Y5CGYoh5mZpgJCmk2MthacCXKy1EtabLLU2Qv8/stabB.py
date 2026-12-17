import itertools,sys
def run(l):
    # field elements as (a,b) = a+b*i in F_l[i]/(i^2+1); for l=1 mod 4 this is F_l x F_l but we only need B points, fine as ring F_l[i]
    def add(x,y): return ((x[0]+y[0])%l,(x[1]+y[1])%l)
    def sub(x,y): return ((x[0]-y[0])%l,(x[1]-y[1])%l)
    def mul(x,y): return ((x[0]*y[0]-x[1]*y[1])%l,(x[0]*y[1]+x[1]*y[0])%l)
    def inv(x):
        n=(x[0]*x[0]+x[1]*x[1])%l
        if n==0: return None
        ni=pow(n,l-2,l); return ((x[0]*ni)%l,(-x[1]*ni)%l)
    Z=(0,0);O=(1,0);I=(0,1)
    if l%4==1:
        r=next(t for t in range(l) if (t*t+1)%l==0); I=(r,0)
    # projective points (x:y), normalize
    def norm(P):
        x,y=P
        if y!=Z:
            iy=inv(y)
            if iy is None: return None
            return (mul(x,iy),O)
        return (O,Z)
    def neg(x): return ((-x[0])%l,(-x[1])%l)
    B=[(Z,O),(O,Z),(O,O),(neg(O),O),(I,O),(neg(I),O)]
    B=[norm(P) for P in B]; Bs=set(B)
    if len(Bs)<6: return 'B degenerate'
    cnt=0
    for A,Bv,C in itertools.permutations(B,3):
        # solve lam*Bv + mu*A = C
        det=sub(mul(Bv[0],A[1]),mul(A[0],Bv[1]))
        di=inv(det)
        if di is None: return 'noninv det (ring not field?)'
        lam=mul(sub(mul(C[0],A[1]),mul(A[0],C[1])),di)
        mu=mul(sub(mul(Bv[0],C[1]),mul(C[0],Bv[1])),di)
        M=((mul(lam,Bv[0]),mul(mu,A[0])),(mul(lam,Bv[1]),mul(mu,A[1])))
        def ap(P): return norm((add(mul(M[0][0],P[0]),mul(M[0][1],P[1])),add(mul(M[1][0],P[0]),mul(M[1][1],P[1]))))
        img=set(ap(P) for P in B)
        if img==Bs: cnt+=1
    return cnt
for l in [5,13,17,29,37,41,53]:
    print(l,run(l))
