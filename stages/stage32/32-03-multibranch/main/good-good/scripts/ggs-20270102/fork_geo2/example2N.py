# 定理B の数値確認: mu = 2^(1/N), N = 2*lcm(1..4m+1).
# 単純点 {inf, +-2, c_k = mu^k+mu^-k (k odd <= 4m+1)} の差がすべて奇素数で単数
# (ノルムが ±1) であることを, 必要な a について log|Norm(mu^a -+ 1)| = 0 で確かめる.
import math, cmath
from math import gcd
def lcm(a,b): return a*b//gcd(a,b)
def lognorm(N, a, sign):
    # log|prod_{beta^N=2} (beta^a + sign)|
    s = 0.0
    r = 2.0**(1.0/N)
    for k in range(N):
        b = r*cmath.exp(2j*math.pi*k/N)
        s += math.log(abs(b**a + sign))
    return s
for m in range(1,4):
    L = 1
    for i in range(1,4*m+2): L = lcm(L,i)
    N = 2*L
    need_minus = set()   # mu^a - 1
    need_plus = set()    # mu^a + 1
    ks = list(range(1,4*m+2,2))
    for k in ks:
        need_minus.add(k); need_plus.add(k)         # c_k -+ 2 = mu^-k (mu^k -+ 1)^2
        for kk in ks:
            if kk < k:
                need_minus.add(k-kk); need_minus.add(k+kk)  # c_k - c_kk
    worst = 0.0
    for a in sorted(need_minus):
        assert N % a == 0
        worst = max(worst, abs(lognorm(N,a,-1.0)))
    for a in sorted(need_plus):
        assert N % a == 0 and (N//a) % 2 == 0
        worst = max(worst, abs(lognorm(N,a,+1.0)))
    # 対照: N を割らない指数では単数でない
    ctrl = lognorm(N, N+1, -1.0) if N < 2000 else float('nan')
    print(f"m={m} N={N} needed a(-):{len(need_minus)} a(+):{len(need_plus)} max|log|Norm||={worst:.2e} control a=N+1: {ctrl:.3f}")
