from fractions import Fraction as F
import itertools
class G:
    def __init__(s,a,b=0): s.a=F(a); s.b=F(b)
    def __add__(s,o): return G(s.a+o.a,s.b+o.b)
    def __sub__(s,o): return G(s.a-o.a,s.b-o.b)
    def __mul__(s,o): return G(s.a*o.a-s.b*o.b,s.a*o.b+s.b*o.a)
    def __truediv__(s,o):
        n=o.a*o.a+o.b*o.b; return G((s.a*o.a+s.b*o.b)/n,(s.b*o.a-s.a*o.b)/n)
    def __eq__(s,o): return s.a==o.a and s.b==o.b
INF=None
P={'0':G(0),'inf':INF,'1':G(1),'-1':G(-1),'i':G(0,1),'-i':G(0,-1)}
names=['0','inf','1','-1','i','-i']
def cr(z1,z2,z3,z4):
    # (z1,z2;z3,z4)=((z3-z1)(z4-z2))/((z3-z2)(z4-z1)), drop factors with INF
    def d(x,y):
        if x is INF or y is INF: return None
        return x-y
    num=[d(z3,z1),d(z4,z2)]; den=[d(z3,z2),d(z4,z1)]
    n=G(1); m=G(1)
    for t in num:
        if t is not None: n=n*t
    for t in den:
        if t is not None: m=m*t
    return n/m
def stab(t):
    pos=[k for k in range(6) if t[k]!='0']
    cnt=0
    for perm in itertools.permutations(pos):
        if any(t[a]!=t[b] for a,b in zip(pos,perm)): continue
        z=[P[names[k]] for k in pos]; w=[P[names[k]] for k in perm]
        ok=True
        for j in range(3,len(pos)):
            if not cr(z[0],z[1],z[2],z[j])==cr(w[0],w[1],w[2],w[j]): ok=False;break
        if ok: cnt+=1
    return cnt
for t in ['003333','012333','021333','022233','030333','031233','111333','112233','121233','221111','222011','550055']:
    print(t,stab(t))
