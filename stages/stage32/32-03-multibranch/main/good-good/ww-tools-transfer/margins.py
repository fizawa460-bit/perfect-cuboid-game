# G-G（両脚とも良い）で、1つの窓の素数 p での局所の数えが出す上界と、Problem W が要る一致点 j の比較。
# 一致点の入れ物: 脚1 の B の上の単純な点（剰余円板ごとに一致は1個まで）。V4 の和: 4つの τ の f1 − τ∘f2 の零点の和の半分。
def isprime(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
rows={'row2':lambda n:(2*(n-1)+3, 2*(n-1)+4, n-1, n),   # (要る j, 脚1 の単純な点, 次数1, 次数2)
      'row34':lambda n:(2*n+1,2*n+4,n,n),'row5/6':lambda n:(2*n+2,2*n+4,n,n)}
print("n 窓の素数 行 要るj 入れ物 V4和/2 j-入れ物 j-V4和/2")
for n in [10,12,14,15,16]:
    win=[p for p in range(1,n) if isprime(p) and 3*p>=2*n]
    for r,f in rows.items():
        j,M,d1,d2=f(n)
        print(n,win,r,j,M,2*(d1+d2),j-M,j-2*(d1+d2))
