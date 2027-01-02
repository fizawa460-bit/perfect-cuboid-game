# polynomials in mu over F_p, numpy int64, p < 2^26 (so convolve sums fit)
import numpy as np
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
def primes_below(N,k):
    out=[];n=N
    while len(out)<k:
        n-=1
        if isprime(n): out.append(n)
    return out
class PF:
    def __init__(s,p): s.p=p
    def norm(s,a):
        a=np.asarray(a,dtype=np.int64)%s.p
        nz=np.nonzero(a)[0]
        return a[:nz[-1]+1] if len(nz) else np.zeros(0,dtype=np.int64)
    def const(s,c): return s.norm([c])
    def mono(s,k,c=1):
        a=np.zeros(k+1,dtype=np.int64); a[k]=c%s.p; return a
    def add(s,a,b):
        n=max(len(a),len(b)); r=np.zeros(n,dtype=np.int64)
        r[:len(a)]+=a; r[:len(b)]+=b; return s.norm(r)
    def sub(s,a,b):
        n=max(len(a),len(b)); r=np.zeros(n,dtype=np.int64)
        r[:len(a)]+=a; r[:len(b)]-=b; return s.norm(r)
    def mul(s,a,b):
        if len(a)==0 or len(b)==0: return np.zeros(0,dtype=np.int64)
        return s.norm(np.convolve(a,b))
    def smul(s,c,a): return s.norm((a*(c%s.p))%s.p)
    def inv(s,c): return pow(int(c),s.p-2,s.p)
    def divmod_(s,a,b):
        a=a.copy(); db=len(b)-1; ib=s.inv(b[-1])
        if len(a)-1<db: return np.zeros(0,dtype=np.int64),a
        q=np.zeros(len(a)-db,dtype=np.int64)
        for i in range(len(a)-1,db-1,-1):
            c=(a[i]*ib)%s.p
            if c:
                q[i-db]=c
                a[i-db:i+1]=(a[i-db:i+1]-c*b)%s.p
        return s.norm(q),s.norm(a[:db])
    def gcd(s,a,b):
        a=s.norm(a); b=s.norm(b)
        while len(b):
            a,b=b,s.divmod_(a,b)[1]
        if len(a): a=s.smul(s.inv(a[-1]),a)
        return a
def cyclo_int(n,_c={}):
    # exact integer cyclotomic polynomial coefficients (low->high)
    if n in _c: return _c[n]
    num=[0]*(n+1); num[0]=-1; num[n]=1   # x^n-1
    for d in range(1,n):
        if n%d==0:
            den=cyclo_int(d)
            # exact division num/den
            num=list(num); q=[0]*(len(num)-len(den)+1)
            for i in range(len(num)-1,len(den)-2,-1):
                c=num[i]//den[-1]
                q[i-len(den)+1]=c
                for j in range(len(den)): num[i-len(den)+1+j]-=c*den[j]
            num=q
    _c[n]=num; return num
def phi(n):
    r=n;m=n;d=2
    while d*d<=m:
        if m%d==0:
            while m%d==0: m//=d
            r-=r//d
        d+=1
    if m>1: r-=r//m
    return r
def strip_cyclo(F,g,maxn=3000):
    """remove mu-factors and cyclotomic factors from monic g mod p; return (rest, list)"""
    found=[]
    while len(g)>1 and g[0]==0:
        g=g[1:]; found.append(0)
    for n in range(1,maxn):
        if phi(n)>len(g)-1: 
            if len(g)<=1: break
            continue
        c=F.norm(cyclo_int(n))
        while len(g)-1>=len(c)-1:
            q,r=F.divmod_(g,c)
            if len(r)==0: g=q; found.append(n)
            else: break
    return g,found
