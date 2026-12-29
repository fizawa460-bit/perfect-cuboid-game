import random
exec(open('toy.py').read().split('random.seed(1)')[0])
random.seed(2); tot=bad=0
for trial in range(4000):
    a1,a2=random.choice([(2,0),(0,2),(2,2),(1,1)])
    U=[rnd() for _ in range(a1)]; W=[rnd() for _ in range(a2)]
    if len(set(U+W))<len(U+W): continue
    K=random.randint(1,4)          # half of non-O degree
    k1=K-a1//2; k2=K-a2//2
    if k1<0 or k2<0: continue
    pts=U+W
    # smallest closed disk containing unmatched points: center pts[0], radius min over max valuation diff
    c=pts[0]; r=min(v(x-c) for x in pts[1:]) if len(pts)>1 else 10**9
    D1=[rnd() for _ in range(k1)]; D2=[rnd() for _ in range(k2)]
    for L in (D1,D2):
        for i in range(len(L)):
            if random.random()<0.3: L[i]=c+rnd(r,r+2)
    P1=mul(mul(poly(U),mul(poly(D1),poly(D1))),[F(1),F(p)*random.randint(0,3)])
    P2=mul(mul(poly(W),mul(poly(D2),poly(D2))),[F(1),F(p)*random.randint(0,3)])
    Q=sub(P1,P2)
    if all(x==0 for x in Q): continue
    ex=count_inside(Q)
    j1=sum(1 for a in D1 if v(a-c)>=r); j2=sum(1 for a in D2 if v(a-c)>=r)
    b=min(k1-j1,k2-j2); tot+=1
    if ex<b: bad+=1; print("VIOL",(a1,a2),ex,b)
print("trials",tot,"violations",bad)
