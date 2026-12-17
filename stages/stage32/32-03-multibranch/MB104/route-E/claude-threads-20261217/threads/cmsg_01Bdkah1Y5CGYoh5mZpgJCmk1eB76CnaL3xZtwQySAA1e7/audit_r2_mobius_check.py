# For each ordered pair of 3-tuples of distinct points of B={0,inf,1,-1,i,-i}: let g be the Mobius map sending the first
# triple to the second. Compare the set {(b, g(b)) : b in B, g(b) in B} computed exactly over Q(i) with the same set
# computed for the reduced Mobius map over F_P, for each prime P above p. (Step (iii) of R2 needs these to agree.)
import itertools, sys
sys.path.insert(0,'/home/user/scripts')
from audit_r2_cr_exact import G, B as B0, det
import io, contextlib
def mob(tri, img, mul, sub, div, inf_test):
    pass
# --- char 0 via 2x2 matrices on homogeneous coords
def mat_from(tri, img, R):
    # matrix sending standard (0,inf,1) -> tri : columns
    def tomat(t):
        (a0,a1),(b0,b1),(c0,c1)=t  # points P=0 image a, inf image b, 1 image c
        # M = [b*l, a*m] with l,m s.t. l*b + m*a = c
        D=R['sub'](R['mul'](b0,a1),R['mul'](b1,a0))
        l=R['div'](R['sub'](R['mul'](c0,a1),R['mul'](c1,a0)),D)
        m=R['div'](R['sub'](R['mul'](b0,c1),R['mul'](b1,c0)),D)
        return [[R['mul'](b0,l),R['mul'](a0,m)],[R['mul'](b1,l),R['mul'](a1,m)]]
    A=tomat(tri); Bm=tomat(img)
    # inverse of A (adjugate)
    Ai=[[A[1][1],R['neg'](A[0][1])],[R['neg'](A[1][0]),A[0][0]]]
    M=[[R['add'](R['mul'](Bm[r][0],Ai[0][c]),R['mul'](Bm[r][1],Ai[1][c])) for c in range(2)] for r in range(2)]
    return M
def apply(M,x,R):
    return (R['add'](R['mul'](M[0][0],x[0]),R['mul'](M[0][1],x[1])), R['add'](R['mul'](M[1][0],x[0]),R['mul'](M[1][1],x[1])))
def same(x,y,R): return R['iszero'](R['sub'](R['mul'](x[0],y[1]),R['mul'](x[1],y[0])))
R0=dict(add=lambda a,b:a+b,sub=lambda a,b:a-b,mul=lambda a,b:a*b,div=lambda a,b:a/b,neg=lambda a:G(0)-a,iszero=lambda a:a==G(0))
trip=list(itertools.permutations(range(6),3))
def partial(Bpts,R):
    out={}
    for t in trip:
        for u in trip:
            M=mat_from([Bpts[k] for k in t],[Bpts[k] for k in u],R)
            pm=[]
            for k in range(6):
                y=apply(M,Bpts[k],R)
                for l in range(6):
                    if same(y,Bpts[l],R): pm.append((k,l)); break
            out[(t,u)]=tuple(pm)
    return out
P0=partial(B0,R0)
def Rp(p): return dict(add=lambda a,b:(a+b)%p,sub=lambda a,b:(a-b)%p,mul=lambda a,b:(a*b)%p,div=lambda a,b:(a*pow(b,p-2,p))%p,neg=lambda a:(-a)%p,iszero=lambda a:a%p==0)
def Rp2(p):  # F_p[i], p = 3 mod 4, elements (x,y)
    mul=lambda a,b:((a[0]*b[0]-a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
    def inv(a):
        n=(a[0]*a[0]+a[1]*a[1])%p; ni=pow(n,p-2,p); return ((a[0]*ni)%p,(-a[1]*ni)%p)
    return dict(add=lambda a,b:((a[0]+b[0])%p,(a[1]+b[1])%p),sub=lambda a,b:((a[0]-b[0])%p,(a[1]-b[1])%p),mul=mul,div=lambda a,b:mul(a,inv(b)),neg=lambda a:((-a[0])%p,(-a[1])%p),iszero=lambda a:a[0]%p==0 and a[1]%p==0)
def primes(n): return [q for q in range(3,n) if all(q%d for d in range(2,int(q**.5)+1))]
res={}
for p in primes(int(sys.argv[1]) if len(sys.argv)>1 else 120):
    if p%4==1:
        r=next(x for x in range(p) if x*x%p==p-1)
        embs=[r,p-r]
        variants=[]
        for ii in embs:
            Bp=[(0,1),(1,0),(1,1),(p-1,1),(ii,1),((-ii)%p,1)]
            variants.append(partial(Bp,Rp(p)))
    else:
        o,z=(1,0),(0,0)
        Bp=[(z,o),(o,z),(o,o),((p-1,0),o),((0,1),o),((0,p-1),o)]
        variants=[partial(Bp,Rp2(p))]
    agree=all(v==P0 for v in variants)
    ndiff=sum(sum(1 for k in P0 if v[k]!=P0[k]) for v in variants)
    res[p]=agree; print(p, 'agree' if agree else f'DIFFER ({ndiff} triple pairs)', flush=True)
