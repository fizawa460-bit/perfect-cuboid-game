# extension: try powers g^k, h^m when short pairs fail. Same certificate.
import pickle,math,sys,itertools,os
from fractions import Fraction as Fr
import importlib.util
spec=importlib.util.spec_from_file_location('pp','padic_pp.py'); pp=importlib.util.module_from_spec(spec); spec.loader.exec_module(pp)
Q=pp.Q
data=pickle.load(open('rigid3v2_2_3_4.pkl','rb'))
targets=os.environ['FILTER'].split(';'); l=int(os.environ.get('PRIME','2')); MAXL=int(os.environ.get('MAXL','4'))
def build(O,sq,dd):
    gens={c:[[Q((1 if r==i else -1) if r==cc else 0) for cc in range(3)] for r in range(3)] for i,c in enumerate('abc')}
    for j,c in enumerate('xyz'): gens[c]=pp.exact_rot([sq[i][j] for i in range(3)],[O[i,j] for i in range(3)],dd)
    return gens
def mat(w,gens):
    M=[[Q(1 if i==j else 0) for j in range(3)] for i in range(3)]
    for c in w: M=pp.mm(M,gens[c])
    return M
for name,tg,kind,n,O,smin in data:
    if kind!='compact' or smin<1e-8 or (name+str(tg)) not in targets: continue
    sq=[[Fr(float(O[i,j].real**2)).limit_denominator(400) for j in range(3)] for i in range(3)]
    rads=set()
    for j in range(3):
        for a in range(3):
            for b in range(3):
                q=sq[a][j]*sq[b][j]
                if q: rads.add(pp.sqf(q.numerator*q.denominator))
    rads.discard(1); dd=rads.pop(); Q.d=dd
    f=1 if (l==2 and dd%4 in (2,3)) or dd%l==0 else 2
    gens=build(O,sq,dd)
    def tl(M):
        t=pp.tr(M)-1
        if t.iszero(): return 0
        v=pp.vl(t.norm(),l)/f; return max(0,-v)
    words=[]; fr=['']
    for L in range(MAXL):
        nf=[]
        for w in fr:
            for c in 'abcxyz':
                if w and w[-1]==c: continue
                nf.append(w+c)
        fr=nf; words+=nf
    hyp=[]
    for w in words:
        M=mat(w,gens); t=tl(M)
        if t>0: hyp.append((w,M,t))
    # dedupe cyclic conjugates/inverses
    seen=set(); H=[]
    for w,M,t in hyp:
        key=min(w[i:]+w[:i] for i in range(len(w)))
        key=min(key,min(w[::-1][i:]+w[::-1][:i] for i in range(len(w))))
        if key in seen: continue
        seen.add(key); H.append((w,M,t))
    best=None
    def pw(M,k):
        R=[[Q(1 if i==j else 0) for j in range(3)] for i in range(3)]
        for _ in range(k): R=pp.mm(R,M)
        return R
    def inv(M): # orthogonal: inverse = transpose
        return [[M[j][i] for j in range(3)] for i in range(3)]
    KS=[int(x) for x in os.environ.get('POW','1,2,3').split(',')]
    MINR=float(os.environ.get('MINR','0'))
    H=[x for x in H if x[2]>=MINR*len(x[0])]
    print('using',len(H),flush=True)
    for (g,G,tg_),(h,Hm,th) in itertools.combinations(H,2):
        for k in KS:
            for m in KS:
                L=k*len(g)+m*len(h)
                if best and L>=best[0]: continue
                Gk=pw(G,k); Hm_=pw(Hm,m)
                a=tl(pp.mm(Gk,Hm_)); b=tl(pp.mm(Gk,inv(Hm_)))
                if min(a,b)>abs(k*tg_-m*th): best=(L,(g,k),(h,m),k*tg_,m*th,a,b)
    print(name,tg,'d',dd,'prime',l,'hyp classes',len(H),'best',best,flush=True)
