import itertools
E=[1,2,4]  # e_chi as bitmasks in (Z/2)^3
H=[3,5,6]  # e_chi+e_psi, chi!=psi
def span(vs):
    S={0}
    for v in vs:
        S|={s^v for s in S}
    return len(S)
res={}
for m1 in range(0,5):
  for m2 in range(0,5):
    h=4-m1-m2
    if h<0: continue
    if (m2-m1)%2: continue
    for labs in itertools.product(E,repeat=m1+m2):
      for hs in itertools.product(H,repeat=h):
        vs=list(labs)+list(hs)
        x=0
        for v in vs: x^=v
        if x: continue
        res.setdefault((m1,m2,h),set()).add(span(vs))
for k in sorted(res): print(k,"b-a=",(k[1]-k[0])//2,"mixed" if k[0]>0 and k[1]>0 else "nested/equal","delta",sorted(res[k]))
