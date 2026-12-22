# parse BAD leaf dumps from prove .err files, produce integer witness points (s t c1 c2 c3)
import sys,glob,re,random
from fractions import Fraction as Fr
import lp
def parse(fn):
    L=open(fn).read().split('\n'); out=[]
    for i,l in enumerate(L):
        if l.startswith('BAD leaf'):
            m=int(l.split()[-1]); A=[];B=[]
            for r in L[i+1:i+1+m]:
                p=r.replace('<=','').split(); x=[Fr(q) for q in p]; A.append(x[:5]); B.append(x[5])
            acc=None
            for j in range(i-1,max(0,i-3),-1):
                if L[j].startswith('ACC'): acc=[Fr(q) for q in L[j].split()[1:]]
            out.append((A,B,acc))
    return out
def ok(A,B,x): return all(sum(a*v for a,v in zip(r,x))<=b for r,b in zip(A,B))
def intbb(A,B,c,d):
    st,v=lp.lp_min(c,A,B)
    if st!='opt': return None
    x=list(lp.LASTX)
    fr=[i for i,v in enumerate(x) if v.denominator!=1]
    if not fr: return [int(v) for v in x]
    if d>30: return None
    i=fr[0]; f=x[i].numerator//x[i].denominator
    e=[Fr(int(j==i)) for j in range(5)]
    for A2,B2 in ((A+[e],B+[Fr(f)]),(A+[[-q for q in e]],B+[Fr(-(f+1))])):
        y=intbb(A2,B2,c,d+1)
        if y is not None: return y
    return None
def pts(A,B,acc,cls):
    res=set(); random.seed(0)
    objs=[acc[:5]] if acc else []
    for _ in range(6): objs.append([Fr(random.randint(-3,3)) for _ in range(5)])
    for Bx in (8,20,50,120,500,2000):
        A2=A+[[Fr(int(i==j)) for j in range(5)] for i in range(5)]; B2=B+[Fr(Bx)]*5
        for c in objs:
            st,v=lp.lp_min(c,A2,B2)
            if st!='opt': continue
            x=lp.LASTX
            y=intbb(A2,B2,c,0)
            if y is not None and ok(A,B,y): res.add(tuple(y))
            import itertools
            for d in itertools.product((0,1),repeat=5):
                y=[ (xx.numerator//xx.denominator)+dd for xx,dd in zip(x,d)]
                if ok(A,B,y): res.add(tuple(y))
    r=cls
    out=[]
    for y in res:
        sig=2*y[0]+r[0]; tau=2*y[1]+r[1]; c=[2*y[2+i]+r[2+i] for i in range(3)]
        out.append((2*sig,2*tau)+tuple(c))
    return out
if __name__=="__main__":
    allp=set()
    for fn in sys.argv[1:]:
        cls=tuple(int(ch) for ch in re.search(r'_(\d{5})\.err',fn).group(1))
        for A,B,acc in parse(fn):
            for p in pts(A,B,acc,cls): allp.add(p)
    for p in sorted(allp): print(*p)
