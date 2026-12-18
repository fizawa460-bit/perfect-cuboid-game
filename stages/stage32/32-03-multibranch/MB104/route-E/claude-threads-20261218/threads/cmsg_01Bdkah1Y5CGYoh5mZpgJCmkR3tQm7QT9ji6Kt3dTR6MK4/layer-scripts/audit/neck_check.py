import math, heapq
L = math.acosh(1+math.sqrt(2)); L0 = 2*L
gd = lambda x: 2*math.atan(math.tanh(x/2))
def cm(u):
    if u <= 0: return L0
    return L0-2*u+2*gd(u)*math.cosh(u) if u <= L else 2*gd(L)*math.cosh(u)
def bis(f, lo, hi):
    for _ in range(200):
        m=(lo+hi)/2
        if f(m)>0: hi=m
        else: lo=m
    return lo
for e in (2,3,4,5):
    if cm(1e-12) >= e*L: print(e, 0.0); continue
    print(e, round(bis(lambda u: cm(u)-e*L, 1e-12, 10),5))
# monotonicity in l_gamma of the general bound
def gen(u0, lg):
    if u0 <= lg/2: return lg-2*u0+2*gd(u0)*math.cosh(u0)
    return 2*gd(lg/2)*math.cosh(u0)
bad=0
for i in range(1,300):
    u0=i*0.01
    for j in range(200):
        lg=L0+j*0.05
        if gen(u0,lg+0.05) < gen(u0,lg)-1e-12: bad+=1
    if gen(u0,L0) < cm(u0)-1e-12 or abs(gen(u0,L0)-cm(u0))>1e-9: bad+=1
print("monotone/consistency violations", bad)
# discrete shortest degree-1 loop avoiding the bulge (Dijkstra on fine grid, strip t in [0,lg])
def shortest(u0, lg, nt=600, nu=480, U=3.0):
    dt=lg/nt; du=2*U/nu
    def ok(i,j):
        t=i*dt-lg/2; u=-U+j*du
        return math.cosh(t)*math.cosh(u) >= math.cosh(u0)
    moves=[(a,b) for a in range(-3,4) for b in range(-3,4) if (a,b)!=(0,0) and math.gcd(abs(a),abs(b))==1]
    best=1e9
    # start at t=0 (far from bulge at centre), u=0 by symmetry is optimal start (cosh u minimal); also try a few
    for j0 in (nu//2,):
        dist={ (0,j0):0.0 }; pq=[(0.0,0,j0)]
        while pq:
            d,i,j=heapq.heappop(pq)
            if d>dist.get((i,j),1e18): continue
            if i==nt and j==j0: best=min(best,d); break
            for a,b in moves:
                ii,jj=i+a,j+b
                if not(0<=ii<=nt and 0<=jj<=nu): continue
                if not ok(ii,jj): continue
                um=-U+(j+jj)/2*du
                w=math.hypot(b*du, math.cosh(um)*a*dt)
                nd=d+w
                if nd<dist.get((ii,jj),1e18): dist[(ii,jj)]=nd; heapq.heappush(pq,(nd,ii,jj))
    return best
for u0 in (0.3,0.7,1.0,1.31,1.6,2.0):
    s=shortest(u0,L0)
    print("u0=%.2f  discrete shortest %.4f  bound %.4f  half-circle path %.4f" % (u0, s, cm(u0), L0-2*u0+math.pi*math.sinh(u0) if u0<=L else float('nan')))
