# Newton polygons of orbit polynomials over Q(i) at small primes. Reads PARI-syntax poly from argv path (data, not executed).
import sys, ast
from fractions import Fraction as F
sys.setrecursionlimit(1000000)
def parse(path):
    s=open(path).read().strip().replace('^','**')
    tree=ast.parse(s,mode='eval').body
    # polynomial as dict k -> (re,im) Fractions
    def mul(A,B):
        C={}
        for i,(a,b) in A.items():
            for j,(c,d) in B.items():
                r,im=C.get(i+j,(F(0),F(0))); C[i+j]=(r+a*c-b*d,im+a*d+b*c)
        return C
    def ev(n):
        if isinstance(n,ast.Constant) and isinstance(n.value,int): return {0:(F(n.value),F(0))}
        if isinstance(n,ast.Name):
            if n.id=='x': return {1:(F(1),F(0))}
            if n.id=='I': return {0:(F(0),F(1))}
            raise ValueError(n.id)
        if isinstance(n,ast.UnaryOp) and isinstance(n.op,ast.USub):
            return {k:(-a,-b) for k,(a,b) in ev(n.operand).items()}
        if isinstance(n,ast.BinOp):
            if isinstance(n.op,ast.Pow):
                assert isinstance(n.left,ast.Name) and n.left.id=='x'
                return {n.right.value:(F(1),F(0))}
            A=ev(n.left); B=ev(n.right)
            if isinstance(n.op,ast.Add) or isinstance(n.op,ast.Sub):
                s=1 if isinstance(n.op,ast.Add) else -1
                C=dict(A)
                for k,(a,b) in B.items():
                    r,im=C.get(k,(F(0),F(0))); C[k]=(r+s*a,im+s*b)
                return C
            if isinstance(n.op,ast.Mult): return mul(A,B)
            if isinstance(n.op,ast.Div):
                assert list(B)==[0] and B[0][1]==0
                d=B[0][0]; return {k:(a/d,b/d) for k,(a,b) in A.items()}
        raise ValueError(ast.dump(n)[:80])
    return ev(tree)
def vq(q,l):
    if q==0: return None
    v=0; n,d=q.numerator,q.denominator
    while n%l==0: n//=l; v+=1
    while d%l==0: d//=l; v-=1
    return v
def val(z,l,emb=None):
    a,b=z
    if l==2:
        n=a*a+b*b; v=vq(n,2); return None if v is None else F(v,2)
    if l%4==3:
        vs=[vq(t,l) for t in (a,b) if t!=0]; return min(vs) if vs else None
    # split: emb = s with s^2=-1 mod l^K
    s,K=emb; M=l**K
    den=a.denominator*b.denominator
    A=a*den; B=b*den  # integers
    x=(int(A)+int(B)*s)
    if x%M==0: return F(10**6)
    v=0
    while x%l==0: x//=l; v+=1
    return F(v - vq(F(den),l))
def sqrtm1(l,K):
    s=next(t for t in range(l) if (t*t+1)%l==0)
    M=l
    for _ in range(K.bit_length()+2):
        M=min(M*M,l**K); s=(s - (s*s+1)*pow(2*s,-1,M))%M
    return (s,K)
def newton(P,l,emb=None):
    pts=sorted((k,val(c,l,emb)) for k,c in P.items() if (c[0]!=0 or c[1]!=0))
    hull=[]
    for pt in pts:
        while len(hull)>=2 and (hull[-1][1]-hull[-2][1])*(pt[0]-hull[-2][0])>=(pt[1]-hull[-2][1])*(hull[-1][0]-hull[-2][0]): hull.pop()
        hull.append(pt)
    from collections import Counter
    c=Counter()
    for i in range(len(hull)-1):
        (x0,y0),(x1,y1)=hull[i],hull[i+1]
        c[-F(y1-y0,x1-x0)]+=x1-x0
    return dict(sorted(c.items()))
if __name__=='__main__':
    path=sys.argv[1]; P=parse(path); n=max(P)
    out=[path.split('/')[-1],'deg',n]
    for l in map(int,sys.argv[2].split(',')):
        if l%4==1:
            K=4000; e=sqrtm1(l,K)
            r=[newton(P,l,e), newton(P,l,((-e[0])%(l**K),K))]
        else: r=newton(P,l)
        out.append((l,{str(k):v for k,v in (r.items() if isinstance(r,dict) else [])} if isinstance(r,dict) else [{str(k):v for k,v in x.items()} for x in r]))
    for o in out: print(o)
