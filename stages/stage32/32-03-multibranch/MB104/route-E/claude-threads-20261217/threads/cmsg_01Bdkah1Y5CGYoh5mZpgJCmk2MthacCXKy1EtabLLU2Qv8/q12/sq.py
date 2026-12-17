import pickle,math
from fractions import Fraction as Fr
w=pickle.load(open('/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk2MthacCXKy1EtabLLU2Qv8/q10/w42.pkl','rb'))
def sqclass(n):
    n=abs(n); small={}
    for p in range(2,200000):
        if p>3 and p%2==0: continue
        while n%p==0: small[p]=small.get(p,0)+1; n//=p
    r=math.isqrt(n)
    return {p:e for p,e in small.items() if e%2}, (r*r==n), n.bit_length()
for k,d in w.items():
    d=[Fr(x) for x in d]; d=[x/d[0] for x in d]
    c=d[-1]*(-1)**(len(d)-1)
    print(k,'sign',1 if c>0 else -1,'num',sqclass(c.numerator),'den',sqclass(c.denominator))
