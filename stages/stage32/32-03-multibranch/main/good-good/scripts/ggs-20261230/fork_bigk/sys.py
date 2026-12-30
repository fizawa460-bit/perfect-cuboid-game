# Theorem G-flat (rows 3/4, a=1, N=2n+5): no solution if exists r<=N with
#   Q(r)(N-r) + sum_{j<r} Q(j) > kappa * N^2,  kappa = max_y |Gamma_y ∩ B(2r)|.
# (1) kappa=1 case: minimal r0(N) -> stabilizer systole lambda > 2 r0 suffices.
# (2) for kappa = c (any c), minimal r.
Q=lambda j:(j+1)*(j+2)//2
def ok(N,r,kap): return r<=N and Q(r)*(N-r)+r*(r+1)*(r+2)//6 > kap*N*N
def rmin(N,kap):
    for r in range(1,N+1):
        if ok(N,r,kap): return r
    return None
print("n  N  r0(kappa=1)  needed systole 2r0+1   kmax closed by G++ (n>=3k-4)")
for n in range(20,101,4):
    N=2*n+5; r0=rmin(N,1)
    print(n,N,r0,2*r0+1,(n+4)//3)
print()
print("kappa needed vs r at n=20 (N=45):")
for kap in [1,2,4,8,9,12,16,24]:
    print(kap,rmin(45,kap))
