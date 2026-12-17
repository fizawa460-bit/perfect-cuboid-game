# E52 監査: j=128 の E[p] が Q(i) 上で既約（Γ で動く直線なし）を p<=1000 で独立に確認。
# PARI なしで素朴な点の数え上げ。y^2 = x^3 + A x + B（E52 の ellfromj(128) と同じ係数）。
from fractions import Fraction
A, B = 614400, 655360000
j = Fraction(1728*4*A**3, 4*A**3 + 27*B**2)
print("j =", j)
disc = -16*(4*A**3 + 27*B**2)
def primes(n):
    s = bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2, int(n**.5)+1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
PR = primes(6000)
def ap(l):
    sq = [0]*l
    for y in range(l): sq[y*y % l] += 1
    cnt = 0
    for x in range(l): cnt += sq[(x*x*x + A*x + B) % l]
    return l - cnt   # a_l = l + 1 - #E(F_l)（無限遠点を含む）= l - (アフィン点の数)
bad_l = {l for l in PR if disc % l == 0}
print("悪い素数:", sorted(bad_l))
def legendre(a, p):
    a %= p
    if a == 0: return 0
    return 1 if pow(a, (p-1)//2, p) == 1 else -1
AP = {}
fails = []
for p in PR:
    if p < 3 or p > 1000: continue
    found = None
    for l in PR:
        if l < 3 or l == p or l in bad_l: continue
        if l not in AP: AP[l] = ap(l)
        a = AP[l]
        if l % 4 == 1: t, n = a, l            # l は Q(i) で分解: Frob の特性多項式 x^2 - a x + l
        else: t, n = a*a - 2*l, l*l          # l は惰性: Frob_l^2 の特性多項式
        if legendre(t*t - 4*n, p) == -1:      # 判別式が平方非剰余 ⇔ mod p で既約
            found = l; break
    if found is None: fails.append(p)
print("p in [3,1000] で既約が示せなかった p:", fails)
