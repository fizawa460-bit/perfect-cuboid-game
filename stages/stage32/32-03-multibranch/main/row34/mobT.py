# Search Mobius N over F_p(i): T={x in Bbar: N(x) in Bbar, same class} has exactly one point per class,
# and N maps >=4 points of Bbar into Bbar. (Case "one point per class" of rows 3-4, n=p+1, (S).)
import itertools
def run(p):
    if p%4==1:
        r=next(a for a in range(2,p) if (a*a+1)%p==0)
        el=lambda a,b:((a+b*r)%p,0); mul=lambda x,y:((x[0]*y[0])%p,0); inv=lambda x:(pow(x[0],p-2,p),0)
    else:
        el=lambda a,b:(a%p,b%p)
        mul=lambda x,y:((x[0]*y[0]-x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)
        def inv(x):
            n=(x[0]*x[0]+x[1]*x[1])%p; ni=pow(n,p-2,p); return ((x[0]*ni)%p,(-x[1]*ni)%p)
    add=lambda x,y:((x[0]+y[0])%p,(x[1]+y[1])%p); neg=lambda x:((-x[0])%p,(-x[1])%p)
    Z=el(0,0); O=el(1,0); I=el(0,1); INF='inf'
    pts=[Z,INF,O,neg(O),I,neg(I)]; lab=[0,0,1,1,2,2]
    def ap(M,z):
        a,b,c,d=M
        if z==INF: num,den=a,c
        else: num,den=add(mul(a,z),b),add(mul(c,z),d)
        if den==Z: return INF
        return mul(num,inv(den))
    def to01inf(z1,z2,z3):
        s=lambda x,y:add(x,neg(y))
        if z1==INF: return (Z, s(z2,z3), O, neg(z3))
        if z2==INF: return (O, neg(z1), O, neg(z3))
        if z3==INF: return (O, neg(z1), Z, s(z2,z1))
        A=s(z2,z3); B=s(z2,z1); return (A, neg(mul(z1,A)), B, neg(mul(z3,B)))
    def mm(X,Y):
        return (add(mul(X[0],Y[0]),mul(X[1],Y[2])),add(mul(X[0],Y[1]),mul(X[1],Y[3])),add(mul(X[2],Y[0]),mul(X[3],Y[2])),add(mul(X[2],Y[1]),mul(X[3],Y[3])))
    seen=set(); hits=0; n5=0
    for src in itertools.combinations(range(6),3):
        for img in itertools.permutations(range(6),3):
            Bm=to01inf(*[pts[k] for k in img]); a,b,c,d=Bm; Bi=(d,neg(b),neg(c),a)
            M=mm(Bi,to01inf(*[pts[k] for k in src]))
            ims=tuple(pts.index(w) if w in pts else -1 for w in (ap(M,z) for z in pts))
            if ims in seen: continue
            seen.add(ims)
            nin=sum(1 for t in ims if t>=0)
            T=[x for x in range(6) if ims[x]>=0 and lab[ims[x]]==lab[x]]
            if nin>=4 and sorted(lab[x] for x in T)==[0,1,2]:
                hits+=1
    return hits
for p in [7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73]: print(p,run(p))
