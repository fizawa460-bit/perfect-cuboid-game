import sys,random
from construct import build,compose,inv,cycles,transitive,isprime
def order(x):
    from math import lcm
    o=1
    for c in cycles(x): o=lcm(o,len(c))
    return o
def good(t):
    si,s0,s2,sm=t
    X=compose(si,s0)
    return order(X)>=3 and transitive([X,s2,sm],list(si))
def braid(t,j):  # sigma_j on composition-ordered tuple, preserves product
    t=list(t);a,b=t[j],t[j+1]
    t[j],t[j+1]=compose(a,compose(b,inv(a))),a
    return t
P=int(sys.argv[1]);tot=0;direct=0;bad=[]
random.seed(1)
for p in range(5,P+1,2):
    if not isprime(p): continue
    m=(p-1)//2
    for a in range(0,m+1,2):
        for c in range(0,m+1,2):
            if 2*m-a-c<0: continue
            r=(2*m-a-c)//2
            if r==0 or (a==0 and c==0): continue   # S45 exceptions
            tot+=1
            t=list(build(p,a,c,r))
            if good(t): direct+=1; continue
            ok=False
            # pure braids keeping s_inf,s0 positions as types: use sigma_1^2 (on s0,s2), sigma_2 combos
            for trial in range(400):
                u=list(t)
                for _ in range(random.randint(1,6)):
                    j=random.choice([1,2]); u=braid(u,j); u=braid(u,j)  # full twists keep type order
                if good(u): ok=True;break
            if not ok: bad.append((p,a,c,r))
print("P",P,"cases",tot,"direct",direct,"bad",bad[:20],len(bad))
