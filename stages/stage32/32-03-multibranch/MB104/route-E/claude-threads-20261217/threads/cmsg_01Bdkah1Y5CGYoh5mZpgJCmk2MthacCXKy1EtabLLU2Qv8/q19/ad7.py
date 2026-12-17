from fractions import Fraction as Fr
l=7; N=80; M=l**N
# Hensel for u: 1771561u^3 + 56499619u^2 - 10320453*49 u + 531441*7^4 = 0
co=[531441*7**4, -10320453*49, 56499619, 1771561]
def ev(c,x,m): return sum(a*pow(x,i,m) for i,a in enumerate(c))%m
def dv(c,x,m): return sum(i*a*pow(x,i-1,m) for i,a in enumerate(c) if i)%m
u=-1%l
for _ in range(10):
    u=(u-ev(co,u,M)*pow(dv(co,u,M),-1,M))%M
assert ev(co,u,M)==0
c=Fr(u,49)
rels=[[-78102144, -91260837, -100038202, 7891499],[-1874451456, -842697027, 16704453898, 21979259533],[-26034048, -39670479, 173802706, 276202465],[6872988672, -4883877909, 55271482310, 75938460059],[-19525536, 29163159, -543765530, -718126409],[13017024, 56370897, -329164286, -481381439],[937225728, -5923776969, 60233066014, 83752478887],[-2732950222848, 5107753584549, 23695343992474, 21511587062581],[196772416045056, 1633880172492711, -11936438519710210, -17287901516755177],[-787089664180224, 2678399855371449, -23498451218254078, -33208245769545847]]
names=['e1','e0','p1','p0','f','b4','b3','b2','b1','b0']
X={}
for nm,(d,a0,a1,a2) in zip(names,rels):
    X[nm]=-(a0+a1*c+a2*c*c)/d
def v(x):
    if x==0: return 99
    n,dd=x.numerator,x.denominator;k=0
    while n%l==0: n//=l;k+=1
    while dd%l==0: dd//=l;k-=1
    return k
for k_ in X: print(k_, v(X[k_]))
# polynomials low->high
def pmul(a,b):
    r=[Fr(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def shift(a,t):  # a(w+t)
    r=[Fr(0)]
    pw=[Fr(1)]
    res=[Fr(0)]*len(a)
    for i,x in enumerate(a):
        # (w+t)^i
        for j in range(i+1):
            from math import comb
            res[j]+=x*comb(i,j)*t**(i-j)
    return res
def np_(a):
    pts=[(i,v(x)) for i,x in enumerate(a) if v(x)<90]
    i=0;res=[]
    while i<len(pts)-1:
        best=None
        for j in range(i+1,len(pts)):
            s=Fr(pts[j][1]-pts[i][1],pts[j][0]-pts[i][0])
            if best is None or s<=best[0]: best=(s,j)
        s,j=best;res.append((str(-s),pts[j][0]-pts[i][0]));i=j
    return res
E=[X['e0'],X['e1'],Fr(1)];P=[X['p0'],X['p1'],Fr(1)];B=[X['b0'],X['b1'],X['b2'],X['b3'],X['b4'],Fr(1)]
f=X['f']
mu=Fr(4)/(-64*c*c)
print('c',v(c),'f',v(f),'f-1',v(f-1),'mu',v(mu))
for nm,poly in [('E',E),('P',P),('B',B)]:
    for tn,t in [('0',Fr(0)),('1',Fr(1)),('f',f)]:
        print(nm,'roots - ',tn, np_(shift(poly,t)))
# check identity (w-1)E^4F^2 - mu P^4 - w B^2 = 0 approx
E4=pmul(pmul(E,E),pmul(E,E));F2=pmul([-f,Fr(1)],[-f,Fr(1)])
L=pmul(pmul([Fr(-1),Fr(1)],E4),F2);P4=pmul(pmul(P,P),pmul(P,P));B2=pmul([Fr(0),Fr(1)],pmul(B,B))
res=[L[i]-mu*(P4[i] if i<len(P4) else 0)-B2[i] for i in range(len(L))]
print('residual vals',[v(x) for x in res])
