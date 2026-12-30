# Independent check of PR #1989 legs over F_29: fiber multiplicities over 0, inf, 1, -1, i, -i.
import re
p=29; I=12  # 12^2 = -1 mod 29
def trim(a):
    while a and a[-1]%p==0: a.pop()
    return a
def sub(a,b):
    n=max(len(a),len(b)); return trim([((a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0))%p for i in range(n)])
def mul(a,b):
    if not a or not b: return []
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
    return trim(r)
def divmod_(a,b):
    a=a[:]; q=[0]*max(1,len(a)-len(b)+1); inv=pow(b[-1],p-2,p)
    while len(a)>=len(b) and a:
        c=a[-1]*inv%p; d=len(a)-len(b); q[d]=c
        for i,y in enumerate(b): a[i+d]=(a[i+d]-c*y)%p
        trim(a)
    return trim(q),a
def gcd(a,b):
    while b: a,b=b,divmod_(a,b)[1]
    return a
def deriv(a): return trim([(i*a[i])%p for i in range(1,len(a))])
def mults(F):
    # multiset of root multiplicities over F_29-bar via repeated gcd (multiplicities < p)
    res=[]; F=F[:]; k=1
    # Yun-style: count distinct roots by multiplicity
    g=gcd(F,deriv(F)); w=divmod_(F,g)[0] if len(g)>1 else F; 
    m={}
    while len(w)>1:
        y=gcd(w,g) if len(g)>1 else [1]
        z=divmod_(w,y)[0]
        if len(z)>1: m[k]=len(z)-1
        k+=1; w=y
        g=divmod_(g,y)[0] if len(y)>1 else g
    return m
for line in open('legs29_from_pr1989.txt'):
    mm=re.match(r'LEG (\d+) N=([\d,]+), D=([\d,]+),',line)
    if not mm: continue
    lab=mm.group(1); N=list(map(int,mm.group(2).split(','))); D=list(map(int,mm.group(3).split(',')))
    P=[0]*16; Q=[0]*15
    for i,c in enumerate(N): P[2*i+1]=c
    for i,c in enumerate(D): Q[2*i]=c
    P=trim(P); Q=trim(Q)
    out=[]
    for name,c in [('0',0),('1',1),('-1',p-1),('i',I),('-i',p-I)]:
        F=sub(P,[x*c%p for x in Q]); out.append((name,mults(F)))
    minf=mults(Q); 
    dinf=len(P)-len(Q)  # multiplicity of x=inf in fiber over inf
    minf=dict(minf); minf[dinf]=minf.get(dinf,0)+1
    out.insert(1,('inf',minf))
    ks=[o[1].get(2,0) for o in out]; other=[o for o in out if any(k>2 for k in o[1])]
    crit=gcd(mul(deriv(P),Q) and sub(mul(deriv(P),Q),mul(P,deriv(Q))),[1])
    print(lab,'k=(0,inf,1,-1,i,-i)',ks,'sum',sum(ks),'higher' if other else '')
print('--- correct reading: f = x N(x)^2 / D(x)^2 ---')
res={}
for line in open('legs29_from_pr1989.txt'):
    mm=re.match(r'LEG (\d+) N=([\d,]+), D=([\d,]+),',line)
    if not mm: continue
    lab=mm.group(1); N=trim(list(map(int,mm.group(2).split(',')))); D=trim(list(map(int,mm.group(3).split(','))))
    xN2=[0]+mul(N,N); D2=mul(D,D)
    ok = len(gcd(N,D))==1 and N[0]%p and D[0]%p and len(gcd(N,deriv(N)))==1 and len(gcd(D,deriv(D)))==1
    ks=[]
    for c in [1,p-1,I,p-I]:
        F=sub(xN2,[x*c%p for x in D2]); m=mults(F)
        if any(k>2 for k in m): ok=False
        ks.append(m.get(2,0))
    good = ok and sum(ks)==14 and ''.join(map(str,ks))==lab
    print(lab, ks, 'OK' if good else 'BAD')
    res[lab]=res.get(lab,0)+1
print(res)
