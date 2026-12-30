# p-adic ping-pong for real (compact) rigid configs whose generator entries lie in one quadratic field Q(sqrt d).
# Valuation at a prime l with a unique prime above it (ramified or inert): v(x)=v_l(N(x))/f.
# Translation length on the Bruhat-Tits tree: len(g)=max(0,-v(tr(g)-1)).
# Certificate: g,h hyperbolic and min(len(gh),len(gh^-1)) > |len g - len h|  =>  axes disjoint or overlap < min => <g,h> free.
import pickle, itertools, sys, math
import numpy as np
from fractions import Fraction as Fr
def sqf(n):
    s=1
    if n<0: s=-1;n=-n
    m=1;k=2
    while k*k<=n:
        while n%(k*k)==0: n//=k*k
        if n%k==0: m*=k;n//=k
        k+=1
    return s*m*n
def ratsqrt(fr):
    a,b=fr.numerator,fr.denominator
    ra,rb=math.isqrt(a),math.isqrt(b)
    assert ra*ra==a and rb*rb==b, fr
    return Fr(ra,rb)
class Q:
    d=None
    def __init__(s,a,b=0): s.a=Fr(a); s.b=Fr(b)
    def __add__(s,o): o=o if isinstance(o,Q) else Q(o); return Q(s.a+o.a,s.b+o.b)
    __radd__=__add__
    def __sub__(s,o): o=o if isinstance(o,Q) else Q(o); return Q(s.a-o.a,s.b-o.b)
    def __mul__(s,o): o=o if isinstance(o,Q) else Q(o); return Q(s.a*o.a+Q.d*s.b*o.b,s.a*o.b+s.b*o.a)
    __rmul__=__mul__
    def norm(s): return s.a*s.a-Q.d*s.b*s.b
    def iszero(s): return s.a==0 and s.b==0
    def val(s): return float(s.a+s.b*math.sqrt(Q.d))
def vl(fr,l):
    if fr==0: return math.inf
    n,dd=fr.numerator,fr.denominator; v=0
    while n%l==0: n//=l; v+=1
    while dd%l==0: dd//=l; v-=1
    return v
def mm(A,B): return [[sum((A[i][k]*B[k][j] for k in range(3)),Q(0)) for j in range(3)] for i in range(3)]
def tr(A): return A[0][0]+A[1][1]+A[2][2]
def exact_rot(u_sq, u_num, d):
    # entries of 2uu^T - I
    R=[[None]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            q=u_sq[i]*u_sq[j]
            if q==0: c=Q(0)
            else:
                m=sqf(q.numerator*q.denominator)
                r=ratsqrt(q/m) if m!=1 else ratsqrt(q)
                sg=1 if (u_num[i]*u_num[j]).real>0 else -1
                if m==1: c=Q(sg*r)
                else:
                    assert m==d,(m,d); c=Q(0,sg*r)
            R[i][j]=2*c-(1 if i==j else 0)
    return R
if __name__=='__main__':
    data=pickle.load(open(sys.argv[1],'rb'))
    MAXL=int(sys.argv[2]) if len(sys.argv)>2 else 6
    for name,tg,kind,n,O,smin in data:
        if kind!='compact' or smin<1e-8: continue
        import os
        FL=os.environ.get('FILTER')
        if FL and (name+str(tg)) not in FL.split(';'): continue
        sq=[[Fr(float(O[i,j].real**2)).limit_denominator(400) for j in range(3)] for i in range(3)]
        if max(abs(float(sq[i][j])-O[i,j].real**2) for i in range(3) for j in range(3))>1e-12: print(name,tg,'skip: irrational squares'); continue
        rads=set()
        for j in range(3):
            for a in range(3):
                for b in range(3):
                    q=sq[a][j]*sq[b][j]
                    if q: rads.add(sqf(q.numerator*q.denominator))
        rads.discard(1)
        if len(rads)>1: print(name,tg,'skip: field',sorted(rads)); continue
        d=rads.pop() if rads else 5; Q.d=d
        gens={}
        for i,c in enumerate('abc'):
            gens[c]=[[Q(-1 if r!=c2 else 1) if r==c2 or True else 0 for c2 in range(3)] for r in range(3)]
            gens[c]=[[Q((1 if r==i else -1) if r==c2 else 0) for c2 in range(3)] for r in range(3)]
        for j,c in enumerate('xyz'):
            gens[c]=exact_rot([sq[i][j] for i in range(3)],[O[i,j] for i in range(3)],d)
        # checks: involution, orthogonality exact
        ok=True
        for c,M in gens.items():
            I=mm(M,M)
            if any(not (I[i][j]-(1 if i==j else 0)).iszero() for i in range(3) for j in range(3)): ok=False
        # numeric agreement
        for j,c in enumerate('xyz'):
            u=O[:,j]; Rn=2*np.outer(u,u)-np.eye(3)
            if np.max(np.abs(np.array([[gens[c][i][k].val() for k in range(3)] for i in range(3)])-Rn.real))>1e-9: ok=False
        if not ok: print(name,tg,'exact build failed'); continue
        # words: reduced (no aa), all lengths <= MAXL
        letters='abcxyz'
        words={'':[[Q(1 if i==j else 0) for j in range(3)] for i in range(3)]}
        frontier=['']
        for L in range(MAXL):
            nf=[]
            for w in frontier:
                for c in letters:
                    if w and w[-1]==c: continue
                    nw=w+c; words[nw]=mm(words[w],gens[c]); nf.append(nw)
            frontier=nf
        best=None
        for l in (2,3):
            f=1 if (d%l==0 or (l==2 and d%4 in (2,3))) else None
            # decide splitting type of l in Q(sqrt d): ramified if l|disc; for odd l inert if d non-residue
            if l==2: f=1 if d%4 in (2,3) else (2 if d%8==5 else 0)
            else: f=1 if d%l==0 else (2 if pow(d%l,(l-1)//2,l)==l-1 else 0)
            if f==0: continue  # split: two primes, skip
            def v(x): 
                nm=x.norm(); return vl(nm,l)/f
            tl={}
            for w,M in words.items():
                if not w: continue
                t=tr(M)-1
                tl[w]=max(0,-v(t)) if not t.iszero() else 0
            hyp=sorted([w for w in tl if tl[w]>0],key=len)
            def inv(w): return w[::-1]
            def red(w):
                out=[]
                for c in w:
                    if out and out[-1]==c: out.pop()
                    else: out.append(c)
                return ''.join(out)
            def length(w):
                w=red(w)
                if w in words: M=words[w]
                else:
                    M=words['']
                    for c in w: M=mm(M,gens[c])
                t=tr(M)-1
                return max(0,-v(t)) if not t.iszero() else 0
            for g,h in itertools.combinations(hyp[:int(__import__('os').environ.get('HMAX','80'))],2):
                if best and len(g)+len(h)>=best[0]: continue
                a=length(g+h); b=length(g+inv(h))
                if min(a,b)>abs(tl[g]-tl[h]):
                    best=(len(g)+len(h),l,g,h,tl[g],tl[h],a,b)
        print(name,tg,'d=%d'%d,'best',best,flush=True)
