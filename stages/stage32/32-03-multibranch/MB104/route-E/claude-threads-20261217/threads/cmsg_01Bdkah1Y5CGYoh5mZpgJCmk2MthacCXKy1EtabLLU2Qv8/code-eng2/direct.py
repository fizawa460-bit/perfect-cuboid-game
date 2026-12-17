import sys
sys.path.insert(0,'/home/user/w11/hk')
from fractions import Fraction as F
exec(open('/home/user/w11/hk/hk2.py').read().split("N=int(sys.argv[1])")[0])
def q2sizes(lam):
    L=len(lam)+ (len(lam)%2)  # even number of beads
    b=[ (lam[i] if i<len(lam) else 0)+L-1-i for i in range(L)]
    out=[]
    for r in (0,1):
        s=sorted([x//2 for x in b if x%2==r])
        out.append(sum(s[i]-i for i in range(len(s))))
    return out
def q4p1(lam):
    L=len(lam); L+= (-L)%4
    b=[ (lam[i] if i<len(lam) else 0)+L-1-i for i in range(L)]
    out=[]
    for r in range(4):
        s=sorted([x//4 for x in b if x%4==r])
        out.append(sum(s[i]-i for i in range(len(s))))
    return out
JM=int(sys.argv[1]); core=tuple(int(c) for c in sys.argv[2]) if sys.argv[2]!='-' else ()
cs=sum(core)
W0=[];WcL=[];Wc=[]
for j in range(JM+1):
    n=4*j+cs; a=F(0);b=F(0);cc=F(0)
    for lam in parts(n):
        co,_=core_sign(lam,4)
        if co!=core: continue
        _,s2=core_sign(lam,2); c,Ho,H4=stats(lam)
        w=F(s2*Ho,H4*H4)
        n0,n1=q2sizes(lam)
        a+=w; b+=w*c*(n0-n1); cc+=w*c
    W0.append(a);WcL.append(b);Wc.append(cc)
print("sum w",[str(x) for x in W0])
print("sum w c L",[str(x) for x in WcL])
print("sum w c",[str(x) for x in Wc])
