import sys
from math import isqrt
N=int(sys.argv[1])
s=bytearray([1])*(N+1);s[0]=s[1]=0
for i in range(2,isqrt(N)+1):
    if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
def reps(p):
    # returns dict ell -> (R2,R3)
    d={}
    for e in (2,3):
        y=1
        while 2**e*y*y<p:
            r=p-2**e*y*y; x=1
            while x*x<=r:
                if r%(x*x)==0:
                    l=r//(x*x)
                    if s[l]: d.setdefault(l,[0,0])[e-2]+=1
                x+=2
            y+=1
    return d
stats={}
bad=[]
for p in range(7,N+1,8):
    if not s[p]: continue
    d=reps(p)
    tot=sum(a+b for l,(a,b) in d.items() if l>=5)
    odd=[l for l,(a,b) in d.items() if l>=5 and (a+b)%2]
    t3=sum(d.get(3,[0,0]))
    stats[(tot%2,t3%2)]=stats.get((tot%2,t3%2),0)+1
    if not odd: bad.append(p)
print(stats); print('no odd ell:',bad[:20],len(bad))
