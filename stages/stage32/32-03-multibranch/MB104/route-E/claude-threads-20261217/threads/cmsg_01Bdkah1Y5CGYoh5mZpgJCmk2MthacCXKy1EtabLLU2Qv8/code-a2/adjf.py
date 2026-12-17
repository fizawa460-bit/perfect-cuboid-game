from fractions import Fraction as Fr
def sig(n,k): return sum(e**k for e in range(1,n+1) if n%e==0)
NN=200
# eta(q)^8 eta(q^2)^8 = q * prod (1-q^n)^8 (1-q^{2n})^8
P=[0]*NN; P[0]=1
def mulfac(P,step,exp):
    for _ in range(exp):
        for i in range(NN-1,step-1,-1): P[i]-=P[i-step]
for n in range(1,NN):
    mulfac(P,n,8)
    if 2*n<NN: mulfac(P,2*n,8)
c8=lambda d: P[d-1]
def sadj(d):
    v=Fr(d,5760)*(15*d**3*sig(d,1)-60*d*d*sig(d,1)-21*d*d*sig(d,3)+78*d*sig(d,3)+5*d*sig(d,5)-18*sig(d,5)+c8(d))
    return v
if __name__=='__main__':
    b={int(l.split()[0]):int(l.split()[1]) for l in open('/home/user/w11/a2/adj2f.txt')}
    print('check',all(sadj(d)==v for d,v in b.items()), [c8(d) for d in (3,5,7,11)])
    for d in range(57,80,2): print(d,sadj(d))
