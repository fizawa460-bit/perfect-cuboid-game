# Free-orbit / finite-stabilizer isoperimetric bound (Coulhon–Saloff-Coste style) + Wilkie–van den Dries growth.
# X finite, |sX\X| <= a for each generator s, all points of X in orbits with stabilizer order k.
# If exists r with (r+1)(r+2)/2 >= 2kN and 2ra < N  -> contradiction.
def closes(N,a,k):
    r=0
    while 2*r*a<N:
        if (r+1)*(r+2)//2>=2*k*N and (r+1)*(r+2)>=4*k*N: return r
        r+=1
    return None
for name,a,Nf in [('rows3/4',1,lambda n:2*n+5),('rows5/6',2,lambda n:2*n+6),('row2',3,lambda n:2*n+4)]:
    print(name)
    for k in [1,2,3,4,5,6,8,10]:
        ns=[n for n in range(2,400) if closes(Nf(n),a,k) is not None]
        c=[n for n in ns if all(closes(Nf(t),a,k) is not None for t in range(n,400))]; nmin=min(c) if c else None
        print('  k=%d: closes for all n >= %s (checked n<400)'%(k,nmin))
    print('  n multiples of 4 that fail at k=1:',[n for n in range(4,60,4) if closes(Nf(n),a,1) is None])
