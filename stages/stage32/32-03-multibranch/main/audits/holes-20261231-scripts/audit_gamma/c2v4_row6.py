# Rows 5/6 with one leg C2, other V4: parity allows D to split as {w1,w2 | no u} + {u1,u2 | no w}.
# Each piece then has boundary a=2 (one side), size >= n+3. Check G++ closure for that case.
def Q(j): return (j+1)*(j+2)//2
def closes(N,a,k):
    S=0
    for r in range(0,N//a+1):
        if a*r>N: break
        if Q(r)*(N-a*r)+a*S>k*N*N: return r
        S+=Q(r)
    return None
cov={4,8,12,16}
for k in range(1,5):
    bad=[n for n in range(4,401,2) if n not in cov and n%2==0 and not all(closes(Nj,2,k) is not None for Nj in range(n+3,2*n+6))]
    print('k',k,'split(2w|2u) open even n:',bad[:30])
