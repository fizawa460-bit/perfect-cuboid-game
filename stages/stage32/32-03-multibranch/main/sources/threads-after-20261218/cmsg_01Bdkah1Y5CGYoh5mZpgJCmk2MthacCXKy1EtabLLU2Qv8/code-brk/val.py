import sys
sys.path.insert(0,'/home/user/w11/engN');sys.path.insert(0,'/home/user/w11/a2c')
from direct import rows,quots
P=2147483647
def content(mu): return sum(x*(x-1)//2-i*x for i,x in enumerate(mu))
mons=[(i,j,k,l) for i in range(3) for j in range(3-i) for k in range(4) for l in range(4-k)]
lines=[l.split() for l in open('t12.txt').read().split('\n')[1:] if l]
bad=0
for n in range(6):
    S=[0]*len(mons)
    for wt,q in rows[n]:
        a=sum(q[0][0]);b=sum(q[1][0]);c0=content(q[0][0]);c1=content(q[1][0])
        for m,(i,j,k,l) in enumerate(mons): S[m]+=wt*a**i*b**j*c0**k*c1**l
    Sm=[x.numerator*pow(x.denominator,P-2,P)%P for x in S]
    C=[int(x) for x in lines[n][1:]]
    bad+=sum(1 for x,y in zip(Sm,C) if x!=y)
print('mismatch',bad)
