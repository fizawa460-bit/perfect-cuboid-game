# improved Theorem G: contradiction if exists r with r*a<N and Q(r)*(N-r*a) > k*N^2, Q(r)=(r+1)(r+2)/2
def ok(N,a,k):
    for r in range(1,N):
        if r*a>=N: break
        Q=(r+1)*(r+2)//2
        if Q*(N-r*a)>k*N*N: return r
    return None
rows={'row34':(1,5),'row56':(2,6),'row2':(3,4)}
for name,(a,c) in rows.items():
    for k in [1,2,3,4,6,8,12]:
        bad=[n for n in range(4,400) if ok(2*n+c,a,k) is None]
        print(name,'k=%d'%k,'open n<400:',(bad[:12],'...max',max(bad)) if bad else 'none')
for n in (20,24):
    N=2*n+6; print('row56 n=%d N=%d r='%(n,N),ok(N,2,1))
