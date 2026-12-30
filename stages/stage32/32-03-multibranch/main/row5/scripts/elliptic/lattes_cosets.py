# U=E=C/Z[i], psi(z)=k z + c, Z0=(1+i)/4+1/2 Z[i]; preimage sets on the grid (1/(4n))Z[i]
import itertools,sys
def gi(n):
    return [(a,b) for a in range(-n,n+1) for b in range(-n,n+1) if a*a+b*b==n]
def pre(k,c,n):
    N=4*n; S=set()
    a,b=k
    for x in range(N):
        for y in range(N):
            # k*z = (a+bi)(x+iy)/N
            re=a*x-b*y; im=a*y+b*x
            # value + c  must be in (1+i)/4 + 1/2 Z[i]  mod Z[i]: multiply by 4: (4re/N + 4c) - (1+i) in 2Z[i]
            # 4re/N = re/n ; need integer
            if re% n or im% n: continue
            R=re//n+c[0]; I=im//n+c[1]
            if (R-1)%2==0 and (I-1)%2==0: S.add((x,y))
    return frozenset(S)
for n in range(3,26):
    ks=gi(n)
    if not ks: continue
    sets=set()
    for k in ks:
        for c in [(0,0),(2,0),(0,2),(2,2)]:   # c in 1/2 Z[i], scaled by 4
            s=pre(k,c,n); assert len(s)==4*n,(n,k,c,len(s)); sets.add(s)
    sets=list(sets); best=0
    for s,t in itertools.combinations(sets,2):
        best=max(best,len(s&t))
    print(n,len(ks),len(sets),"max intersection on U:",best,"(row5 needs",4*n-4,")")
