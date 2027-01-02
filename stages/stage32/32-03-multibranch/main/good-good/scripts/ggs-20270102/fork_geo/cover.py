# For odd k,k' in [1,4m+1]: forbidden divisors are all d dividing some k-k' (k!=k'), k+k' (k!=k'), or 2k.
# Check: set of even numbers produced == all even e in [2,8m+2], and minimal allowed order is 4m+3.
def forb(m):
    K=range(1,4*m+2,2); E=set()
    for k in K:
        E.add(2*k)
        for k2 in K:
            if k2!=k: E.add(abs(k-k2)); E.add(k+k2)
    return E
for m in range(1,201):
    E=forb(m)
    assert E==set(range(2,8*m+3,2)), m
    ok=[d for d in range(2,8*m+10) if all(e%d for e in E)]
    assert min(ok)==4*m+3, (m,min(ok))
print("ok m=1..200: forbidden = all even in [2,8m+2]; minimal admissible order = 4m+3")
