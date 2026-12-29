# F_17 上で (14,14) が1因子だった脚について、F̄_17 上で 7 個の共役な (2,2) 成分に割れる場合を除く。
# 割れるなら、分岐しない x0∈F_17 で F(x0,y) の F_17 上の既約因子の次数はすべて 7 の倍数になる（フロベニウスが成分を 7 巡回で回す）。
# だから 7 の倍数でない次数の因子が1つでも出れば、その場合は起きない。
import sys, re
p=17
def trim(a):
    while a and a[-1]%p==0: a.pop()
    return a
def mul(a,b):
    if not a or not b: return []
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
    return trim(r)
def sub(a,b):
    n=max(len(a),len(b)); return trim([((a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0))%p for i in range(n)])
def divmod_(a,b):
    a=a[:]; q=[0]*max(1,len(a)-len(b)+1); inv=pow(b[-1],p-2,p)
    while len(a)>=len(b) and a:
        c=a[-1]*inv%p; d=len(a)-len(b); q[d]=c
        for i,y in enumerate(b): a[i+d]=(a[i+d]-c*y)%p
        trim(a)
    return trim(q),a
def gcd(a,b):
    while b: a,b=b,divmod_(a,b)[1]
    return [x*pow(a[-1],p-2,p)%p for x in a] if a else a
def powmod(base,e,m):
    r=[1]; b=divmod_(base,m)[1]
    while e:
        if e&1: r=divmod_(mul(r,b),m)[1]
        b=divmod_(mul(b,b),m)[1]; e>>=1
    return r
def ddf(f):
    degs=[]; h=[0,1]; d=0; f=f[:]
    while len(f)>1:
        d+=1
        if 2*d>len(f)-1: degs.append(len(f)-1); break
        h=powmod(h,p,f)
        g=gcd(f,sub(h,[0,1]))
        if len(g)>1:
            degs+= [d]*((len(g)-1)//d); f=divmod_(f,g)[0]; h=divmod_(h,f)[1]
    return degs
def ev(c,x): return sum(ci*pow(x,i,p) for i,ci in enumerate(c))%p
for line in open(sys.argv[1] if len(sys.argv)>1 else __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"lift_n15_l17_k7_legs.txt")):
    m=re.match(r'LEG (\d+) N=([\d,]+), D=([\d,]+),',line)
    lab=m.group(1); N=list(map(int,m.group(2).split(','))); D=list(map(int,m.group(3).split(',')))
    P=[0]*16; Q=[0]*15
    for i,c in enumerate(N): P[2*i+1]=c
    for i,c in enumerate(D): Q[2*i]=c
    P=trim(P); Q=trim(Q)
    out=[]
    for x0 in range(p):
        Px,Qx=ev(P,x0),ev(Q,x0)
        num=sub([c*Px%p for c in Q],[c*Qx%p for c in P])   # P(x0)Q(y)-P(y)Q(x0)
        g,r=divmod_(num,[(-x0)%p,1])
        if r or len(g)-1!=14: continue
        dg=[ (c*(i+1))%p for i,c in enumerate(g[1:])]
        if len(gcd(g,trim(dg)))>1 or ev(g,x0)==0: continue   # 重根・x0 との重なり（分岐点）を避ける
        degs=sorted(ddf(g))
        out.append((x0,degs))
    ok=[o for o in out if any(d%7 for d in o[1])]
    print(lab, 'x0の数',len(out), '7の倍数でない因子が出た x0:', ok[0] if ok else None)
