P=2147483647
def rr(x,P=P):
    # rational reconstruction
    a0,a1=P,x%P;b0,b1=0,1
    import math
    B=int(math.isqrt(P//2))
    while a1>B:
        q=a0//a1;a0,a1=a1,a0-q*a1;b0,b1=b1,b0-q*b1
    from fractions import Fraction
    if b1==0 or abs(b1)>B: return None
    return Fraction(a1,b1)
def load(fn):
    L=[l.split() for l in open(fn) if l[0].isdigit()]
    return [[int(x) for x in l[1:]] for l in L]
mons=[(i,j,k,l) for i in range(3) for j in range(3-i) for k in range(4) for l in range(4-k)]
