from fractions import Fraction as Fr
def sig(n,k): return sum(e**k for e in range(1,n+1) if n%e==0) if n>0 else 0
M=2700
prod=[1]+[0]*(M-1)
for n in range(1,M):
    for _ in range(8):
        for i in range(M-1,n-1,-1): prod[i]-=prod[i-n]
    if 2*n<M:
        for _ in range(8):
            for i in range(M-1,2*n-1,-1): prod[i]-=prod[i-2*n]
c8=[0]+prod[:M-1]
def sadj(d):
    s1,s3,s5=sig(d,1),sig(d,3),sig(d,5)
    v=Fr(d,5760)*(15*d**3*s1-60*d*d*s1-21*d*d*s3+78*d*s3+5*d*s5-18*s5+c8[d])
    assert v.denominator==1;return int(v)
