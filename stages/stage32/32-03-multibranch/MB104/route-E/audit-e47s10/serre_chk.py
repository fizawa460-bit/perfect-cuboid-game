# E0: y^2=x^3+x^2+x+1 (j=128, good outside 2). Frobenius at q = 1 mod 4 lies in Gal(Qbar/K), K=Q(i).
# Serre 1972 Prop.19 (l>=5): G contains SL2(F_l) if G has s1: tr!=0, tr^2-4det nonzero square;
# s2: tr!=0, tr^2-4det non-square; s3: u=tr^2/det not in {0,1,2,4}, u^2-3u+1!=0.
def primes(n):
    s=[1]*n; s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=[0]*len(s[i*i::i])
    return [i for i in range(n) if s[i]]
PR=primes(20000)
def ap(q):
    sq=[0]*q
    for y in range(q): sq[y*y%q]+=1
    return q-sum(sq[(x**3+x*x+x+1)%q] for x in range(q))
fro=[(q,ap(q)) for q in PR if q%4==1 and q<6000]
def leg(a,l): a%=l; return 0 if a==0 else (1 if pow(a,(l-1)//2,l)==1 else -1)
bad=[]
for l in [p for p in PR if 5<=p<400]:
    c1=c2=c3=False
    for q,a in fro:
        if q==l: continue
        t=a%l; d=q%l; D=(t*t-4*d)%l
        if t!=0 and D!=0:
            if leg(D,l)==1: c1=True
            else: c2=True
        if t!=0:
            u=t*t*pow(d,-1,l)%l
            if u not in (0,1,2,4) and (u*u-3*u+1)%l: c3=True
        if c1 and c2 and c3: break
    if not(c1 and c2 and c3): bad.append(l)
print("frob",len(fro),"bad l:",bad)
