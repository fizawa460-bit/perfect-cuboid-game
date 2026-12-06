import itertools
def feas(cap, n1, n2, w1, w2):
    # 2x2 matrix N in [0,cap]; row i sum + w1[i] == n1 mod 2 ; col sum + w2 == n2 mod 2 ; return max total or None
    best=None
    for a,b,c,d in itertools.product(range(cap+1),repeat=4):
        if (a+b+w1[0]-n1)%2 or (c+d+w1[1]-n1)%2 or (a+c+w2[0]-n2)%2 or (b+d+w2[1]-n2)%2: continue
        s=a+b+c+d
        best=s if best is None else max(best,s)
    return best
out={}
for a in range(9,16):
  for (n1,n2,m1,m2) in [(a,a,2,2),(a,a+1,1,3)]:
    j=n1+n2+2
    jp=feas(2,n1,n2,(0,0),(0,0))
    j0=None
    for u in range(m1+1):
      for v in range(m2+1):
        r=feas(4,n1,n2,(u,m1-u),(v,m2-v))
        if r is not None: j0=r if j0 is None else max(j0,r)
    ok = jp is not None and j0 is not None and 2*jp+j0>=j and j<=32
    print((n1,n2),'need',j,'chi',jp,'chi0',j0,'max',None if jp is None else 2*jp+j0,'survive' if ok else 'ELIM')
