import pickle,sys
from fractions import Fraction as Fr
def v(x,p):
    if x==0: return None
    x=Fr(x); n,d=x.numerator,x.denominator; k=0
    while n%p==0: n//=p;k+=1
    while d%p==0: d//=p;k-=1
    return k
def hull(pts):
    pts=sorted(pts);h=[]
    for q in pts:
        while len(h)>=2 and (h[-1][1]-h[-2][1])*(q[0]-h[-2][0])>=(q[1]-h[-2][1])*(h[-1][0]-h[-2][0]): h.pop()
        h.append(q)
    return h
def red(x,p):
    x=Fr(x); return x.numerator*pow(x.denominator,-1,p)%p
def polymod_factor_degs(c,p):
    # c ascending over F_p; return multiset info via gcd with derivative and roots
    import itertools
    def trim(a):
        while a and a[-1]%p==0: a=a[:-1]
        return a
    def pdiv(a,b):
        a=a[:];q=[0]*max(1,len(a)-len(b)+1);inv=pow(b[-1],-1,p)
        while len(a)>=len(b) and a:
            k=len(a)-len(b);f=a[-1]*inv%p;q[k]=f
            for i in range(len(b)): a[i+k]=(a[i+k]-f*b[i])%p
            a=trim(a)
        return q,a
    def gcd(a,b):
        a,b=trim(a),trim(b)
        while b: a,b=b,pdiv(a,b)[1]
        return a
    c=trim([x%p for x in c]); dc=trim([i*c[i]%p for i in range(1,len(c))])
    g=gcd(c,dc)
    roots=[x for x in range(p) if sum(c[i]*pow(x,i,p) for i in range(len(c)))%p==0]
    return len(c)-1, len(g)-1, roots
def analyze(desc,p,label):
    a=desc[::-1]  # ascending
    pts=[(i,v(a[i],p)) for i in range(len(a)) if a[i]!=0]
    h=hull(pts)
    for (x1,y1),(x2,y2) in zip(h,h[1:]):
        s=Fr(y2-y1,x2-x1); L=x2-x1; e=s.denominator
        terms=[]
        for k in range(0,L//e+1):
            i=x1+k*e; val=v(a[i],p) if a[i]!=0 else None
            exp=y1+s*(i-x1)
            terms.append(red(Fr(a[i])/Fr(p)**int(exp),p) if (val is not None and val==exp) else 0)
        deg,gdeg,roots=polymod_factor_degs(terms,p)
        print(label,'root v=',-s,'count',L,'e>=',e,'residual deg',deg,'gcd(f,f\') deg',gdeg,'F_p roots',roots)
d=pickle.load(open(sys.argv[1],'rb'))
for key in sys.argv[3].split(','):
    for p in [int(x) for x in sys.argv[2].split(',')]:
        analyze(d[key],p,f'{key} p={p}')
