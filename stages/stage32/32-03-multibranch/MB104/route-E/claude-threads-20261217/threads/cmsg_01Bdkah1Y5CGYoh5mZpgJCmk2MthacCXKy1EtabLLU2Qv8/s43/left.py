import sys,random;sys.argv=['x','3']
exec(open('/home/user/w11/s45/s45c.py').read().split("P=int")[0])
random.seed(7)
def binv(t,j):
    t=list(t);a,b=t[j],t[j+1]
    t[j],t[j+1]=b,compose(inv(b),compose(a,b))
    return t
tot=0;bad=[];stats={}
for p in range(5,152,2):
    if not isprime(p): continue
    m=(p-1)//2
    for a in range(0,m+1,2):
        for c in range(0,m+1,2):
            if 2*m-a-c<0: continue
            r=(2*m-a-c)//2
            if r==0 or (a==0 and c==0): continue
            tot+=1
            t=list(build(p,a,c,r))
            if good(t): stats['d']=stats.get('d',0)+1;continue
            found=False
            for trial in range(3000):
                u=list(t);L=random.randint(1,8)
                for _ in range(L):
                    j=random.choice([1,2])
                    if random.random()<.5: u=braid(braid(u,j),j)
                    else: u=binv(binv(u,j),j)
                if good(u): found=True;break
            stats['b']=stats.get('b',0)+found
            if not found: bad.append((p,a,c,r))
print('cases',tot,stats,'bad',bad)
