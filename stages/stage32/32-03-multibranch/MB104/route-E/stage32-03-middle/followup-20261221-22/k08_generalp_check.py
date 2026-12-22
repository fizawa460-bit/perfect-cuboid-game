import itertools, random
random.seed(1)

def trim(a,p):
    a=[x%p for x in a]
    while len(a)>1 and a[-1]==0: a.pop()
    return a
def mul(a,b,p):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]=(c[i+j]+x*y)%p
    return trim(c,p)
def powp(a,n,p):
    r=[1]
    for _ in range(n): r=mul(r,a,p)
    return r
def divmodp(a,b,p):
    a,b=trim(a[:],p),trim(b,p)
    q=[0]*max(1,len(a)-len(b)+1); inv=pow(b[-1],-1,p)
    while len(a)>=len(b) and a!=[0]:
        k=len(a)-len(b); coeff=a[-1]*inv%p; q[k]=coeff
        for j in range(len(b)): a[k+j]=(a[k+j]-coeff*b[j])%p
        a=trim(a,p)
    return trim(q,p),trim(a,p)
def det_mod(M,p):
    n=len(M); M=[row[:] for row in M]; d=1
    for i in range(n):
        piv=next((r for r in range(i,n) if M[r][i]%p),None)
        if piv is None: return 0
        if piv!=i: M[i],M[piv]=M[piv],M[i]; d=-d
        d=d*M[i][i]%p; inv=pow(M[i][i],-1,p)
        for r in range(i+1,n):
            f=M[r][i]*inv%p
            for c in range(i,n): M[r][c]=(M[r][c]-f*M[i][c])%p
    return d%p

def k08_det(p,a_finite,lams):
    # a_finite: exponents at 0,1,lam... ; a_inf = 2p-2-sum(a_finite)
    r=len(a_finite)+1
    pts=[0,1]+list(lams)
    assert len(pts)==len(a_finite)
    f=[1]; P0=[1]
    for pt,a in zip(pts,a_finite):
        f=mul(f,powp([(-pt)%p,1],a,p),p)
        P0=mul(P0,powp([(-pt)%p,1],a-1,p),p)
    cols=[]
    for j in range(r-3):
        P=mul(P0,powp([0,1],j,p),p)
        G=mul(P,powp(mul(f,f,p),p-1,p),p)
        E=trim([G[p*k+p-1] if p*k+p-1<len(G) else 0 for k in range((len(G)-1)//p+1)],p)
        Pp,rem=divmodp(E,f,p); assert rem==[0],(p,a_finite,lams,j,rem)
        q,rem2=divmodp(Pp,P0,p); assert rem2==[0]
        cols.append((q+[0]*(r-3))[:r-3])
    M=[[cols[c][row] for c in range(r-3)] for row in range(r-3)]
    return det_mod(M,p),M

# gate p=7 012333: a_inf=1, finite a=[2,3,3,3] at 0,1,lam,mu
for lam,mu in [(2,3),(3,5),(4,6),(2,4)]:
    print('gate',lam,mu,k08_det(7,[2,3,3,3],[lam,mu])[0])

for p in [11,13,17,19]:
    for r in [5,6]:
        bad=[]; tot=0; examples=0
        # sample types: compositions of 2p-2 into r parts 1..p-1
        types=set()
        while len(types)<60:
            cuts=sorted(random.sample(range(1,2*p-2),r-1))
            parts=tuple([cuts[0]]+[cuts[i+1]-cuts[i] for i in range(r-2)]+[2*p-2-cuts[-1]])
            if max(parts)<=p-1: types.add(parts)
        for parts in types:
            tot+=1
            a_inf=parts[0]; a_fin=list(parts[1:])
            found=False
            for trial in range(30):
                lams=random.sample([x for x in range(2,p)],r-3) if r>4 else []
                # r=5: 2 lams, r=6:3 lams ; pts 0,1 + lams = r-1 finite pts
                if len(lams)!=r-3: lams=lams[:r-3]
                d,_=k08_det(p,a_fin,lams)
                if d!=0: found=True; break
            if found: examples+=1
            else: bad.append(parts)
        print(f'p={p} r={r} types={tot} nonzero_example={examples} no_example={len(bad)} {bad[:5]}')

print('--- lambda=0 limit ---')
for p in [7,11,13,17]:
    for r in [5,6]:
        bad=0; tot=0
        types=set()
        while len(types)<40:
            cuts=sorted(random.sample(range(1,2*p-2),r-1))
            parts=tuple([cuts[0]]+[cuts[i+1]-cuts[i] for i in range(r-2)]+[2*p-2-cuts[-1]])
            if max(parts)<=p-1: types.add(parts)
        for parts in types:
            tot+=1
            d,_=k08_det(p,list(parts[1:]),[0]*(r-3))
            if d==0: bad+=1
        print(p,r,'tot',tot,'det0_zero',bad)
print('--- lambda=inf-ish: large? use lam = t^w over rationals mod prime power not done ---')
