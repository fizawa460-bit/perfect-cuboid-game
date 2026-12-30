# p=5: exotic N in PGL2(F5) with |T_N|=3 (Lemma O fails at p=5); structure and fixed points of tau∘N, tau in V4.
exec(open('pgl5.py').read().split("V4=[]")[0].replace("p=int(sys.argv[1]) if len(sys.argv)>1 else 5","p=5"))
def mul(A,Bm):
    a,b,c,d=A; e,f,g,h=Bm
    M=((a*e+b*g)%p,(a*f+b*h)%p,(c*e+d*g)%p,(c*f+d*h)%p)
    for s in M:
        if s: inv=pow(s,-1,p); break
    return tuple(v*inv%p for v in M)
V4=[(1,0,0,1),(p-1,0,0,1),(0,1,1,0),(0,p-1,1,0)]   # z, -z, 1/z, -1/z
P1=[INF]+list(range(p))
def fix(M): return [x for x in P1 if ap(M,x)==x]
from collections import Counter
ex=[]
for M in els:
    T=[x for x in B if lab[ap(M,x)]==lab[x]]
    if len(T)==3: ex.append((M,T))
print('exotic',len(ex))
st=Counter()
for M,T in ex:
    perlab=tuple(sorted(lab[x] for x in T))
    cyc=tuple(sorted((lab[x],lab[ap(M,x)]) for x in B if x not in T))
    nfix=[]
    for t in V4:
        tn=mul(t,M); f=fix(tn)
        nfix.append((len(f),tuple(sorted(f,key=str)), tuple(x in T for x in f)))
    par=sum(1 for nf in nfix if nf[0]==1)
    st[(perlab,len(set(cyc)),par)]+=1
print(st)
# for each exotic N and tau with tau N parabolic: is its fixed point in T?
c=Counter()
for M,T in ex:
    for t in V4:
        f=fix(mul(t,M))
        if len(f)==1: c[f[0] in T]+=1
print('parabolic tauN fixed point in T?',c)
# case (i-c): need one tau0 with tau0∘N having no F5 fixed point (elliptic), and the other three tau with 2 fixed points both in T
ok=0; pat=Counter()
for M,T in ex:
    info=[]
    for t in V4:
        f=fix(mul(t,M)); info.append((len(f),sum(1 for x in f if x in T)))
    pat[tuple(sorted(info))]+=1
    ell=[i for i in info if i[0]==0]
    if len(ell)==1 and all(i==(2,2) for i in info if i[0]!=0): ok+=1
print('fixed-point patterns over V4 (nF5fix, nInT):',pat)
print('exotic N admitting case (i-c):',ok)
