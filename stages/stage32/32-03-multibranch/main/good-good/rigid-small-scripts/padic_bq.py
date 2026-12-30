# p-adic tree ping-pong over K = Q(sqrt2, sqrt3), exact arithmetic. Entries of 2uu^T-I recognized as a + b*sqrt(r), r in {1,2,3,6}.
# v_l(x) = v_l(N_{K/Q}(x))/f (unique prime above l=2 (e=4,f=1) and l=3 (e=2,f=2)).
import pickle,math,sys,itertools,os
import numpy as np
from fractions import Fraction as Fr
S2,S3=math.sqrt(2),math.sqrt(3)
class K:
    __slots__=('c',)
    def __init__(s,c): s.c=tuple(Fr(x) for x in c)   # a + b r2 + c r3 + d r6
    def __add__(s,o): return K([x+y for x,y in zip(s.c,o.c)])
    def __sub__(s,o): return K([x-y for x,y in zip(s.c,o.c)])
    def __mul__(s,o):
        a,b,c,d=s.c; e,f,g,h=o.c
        return K([a*e+2*b*f+3*c*g+6*d*h, a*f+b*e+3*(c*h+d*g), a*g+c*e+2*(b*h+d*f), a*h+d*e+b*g+c*f])
    def conj(s,i,j):
        a,b,c,d=s.c; return K([a,i*b,j*c,i*j*d])
    def norm(s):
        x=s*s.conj(-1,1); y=s.conj(1,-1)*s.conj(-1,-1); z=x*y
        assert z.c[1]==0 and z.c[2]==0 and z.c[3]==0
        return z.c[0]
    def iszero(s): return all(x==0 for x in s.c)
    def num(s): a,b,c,d=s.c; return float(a)+float(b)*S2+float(c)*S3+float(d)*S2*S3
Z=K([0,0,0,0]); ONE=K([1,0,0,0])
def recog(v,D=72):
    for r,sr,idx in ((1,1.0,0),(2,S2,1),(3,S3,2),(6,S2*S3,3)):
        for den in range(1,D+1):
            for k in range(-4*den,4*den+1):
                b=Fr(k,den); a=v-float(b)*sr if r!=1 else v
                fa=Fr(a).limit_denominator(D)
                if abs(float(fa)-a)<1e-11:
                    c=[0,0,0,0]; c[0]=fa
                    if r!=1: c[idx]=b
                    return K(c)
            if r==1: break
    return None
def vl(fr,l):
    if fr==0: return math.inf
    n,d=fr.numerator,fr.denominator; v=0
    while n%l==0: n//=l; v+=1
    while d%l==0: d//=l; v-=1
    return v
F={2:1,3:2}
def mm(A,B): return [[(A[i][0]*B[0][j])+(A[i][1]*B[1][j])+(A[i][2]*B[2][j]) for j in range(3)] for i in range(3)]
def tr(A): return A[0][0]+A[1][1]+A[2][2]
def T(A): return [[A[j][i] for j in range(3)] for i in range(3)]
I3=[[ONE if i==j else Z for j in range(3)] for i in range(3)]
def build(O):
    gens={}
    for i,c in enumerate('abc'): gens[c]=[[K([(1 if r==i else -1),0,0,0]) if r==cc else Z for cc in range(3)] for r in range(3)]
    for j,c in enumerate('xyz'):
        u=O[:,j].real; R=[[None]*3 for _ in range(3)]
        for a in range(3):
            for b in range(3):
                v=2*u[a]*u[b]-(1 if a==b else 0)
                e=recog(v)
                if e is None: return None
                R[a][b]=e
        # exact check: R symmetric, R^2=I
        R2=mm(R,R)
        if any(not (R2[a][b]-I3[a][b]).iszero() for a in range(3) for b in range(3)): return None
        gens[c]=R
    return gens
def tlen(M,l):
    t=tr(M)-ONE
    if t.iszero(): return 0
    return max(0,-vl(t.norm(),l)/F[l])
if __name__=='__main__':
    data=pickle.load(open(sys.argv[1],'rb')); MAXL=int(os.environ.get('MAXL','5')); HMAX=int(os.environ.get('HMAX','150'))
    FL=os.environ.get('FILTER')
    for name,tg,kind,n,O,smin in data:
        if kind!='compact' or smin<1e-8: continue
        if FL and (name+str(tuple(round(x,4) for x in tg))) not in FL.split(';'): continue
        gens=build(O)
        if gens is None: print(name,tuple(round(x,4) for x in tg),'not in Q(r2,r3)',flush=True); continue
        words={'':I3}; fr=['']
        for L in range(MAXL):
            nf=[]
            for w in fr:
                for c in 'abcxyz':
                    if w and w[-1]==c: continue
                    nw=w+c; words[nw]=mm(words[w],gens[c]); nf.append(nw)
            fr=nf
        best=None
        for l in (2,3):
            tl={w:tlen(M,l) for w,M in words.items() if w}
            hyp=sorted([w for w in tl if tl[w]>0],key=len)[:HMAX]
            for g,h in itertools.combinations(hyp,2):
                if best and len(g)+len(h)>=best[0]: continue
                G,H=words[g],words[h]
                a=tlen(mm(G,H),l); b=tlen(mm(G,T(H)),l)
                if min(a,b)>abs(tl[g]-tl[h]): best=(len(g)+len(h),l,g,h,tl[g],tl[h],a,b)
        print(name,tuple(round(x,4) for x in tg),'best',best,flush=True)
