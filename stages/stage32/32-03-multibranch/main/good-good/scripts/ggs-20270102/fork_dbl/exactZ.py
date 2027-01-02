import numpy as np
class ZR:
    def norm(s,a):
        a=np.array(a,dtype=object)
        n=len(a)
        while n and a[n-1]==0: n-=1
        return a[:n]
    def const(s,c): return s.norm([int(c)])
    def mono(s,k,c=1):
        a=np.zeros(k+1,dtype=object); a[:]=0; a[k]=int(c); return a
    def add(s,a,b):
        n=max(len(a),len(b)); r=np.zeros(n,dtype=object); r[:]=0
        r[:len(a)]+=a; r[:len(b)]+=b; return s.norm(r)
    def sub(s,a,b):
        n=max(len(a),len(b)); r=np.zeros(n,dtype=object); r[:]=0
        r[:len(a)]+=a; r[:len(b)]-=b; return s.norm(r)
    def mul(s,a,b):
        if len(a)==0 or len(b)==0: return np.zeros(0,dtype=object)
        return s.norm(np.convolve(a,b))
    def smul(s,c,a): return s.norm(a*int(c))
def exact_div(a,b):
    """divide integer poly a by monic integer poly b; return (q, remainder_is_zero)"""
    a=list(a); db=len(b)-1
    if len(a)-1<db: return None, all(x==0 for x in a)
    q=[0]*(len(a)-db)
    for i in range(len(a)-1,db-1,-1):
        c=a[i]
        if c:
            q[i-db]=c
            for j in range(db+1): a[i-db+j]-=c*b[j]
    return q, all(x==0 for x in a[:db])
