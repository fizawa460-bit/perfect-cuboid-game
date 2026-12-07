# E45 B09: Hodge index + multiplicities on E_s^2, two-sided case.
# Need  sum_q C(mu_q,2) <= p_a(W_Y) - gamma_Y <= 1 + d1*d2 - gamma_Y   (N(h)>=0 dropped)
# Lower bound by equal spreading of J branches over 64 pts of G_B and F branches over 32 pts of G_F.
# Report the worst-case (smallest) ratio  upper/lower over the split j = j_chi + rest; contradiction iff ratio < 1.
from math import comb
def spread(T,m):
    q,r=divmod(T,m); return r*comb(q+1,2)+(m-r)*comb(q,2)
rows=[]
for a in range(8,61,4):
  for typ,j,dels in (('(1,1)',2*a+1,(4,8)),('(2,2)',2*a+2,(2,4)),('(1,3)',2*a+3,(2,4))):
    b=a+1 if typ=='(1,3)' else a
    for d in dels:
      for h in ('h2','h4'):
        best=None
        for jc in range(0,j+1):
          if h=='h2': J=4*d*jc; F=2*d*(j-jc); deg=d*d*a*b; gam=1+d*(j-jc)
          else: J=2*d*jc; F=d*(j-jc); deg=(d*a//2)*(d*b//2) if d>2 else a*b; gam=max(1,1+d*(j-jc)//2-2)
          low=spread(J,64)+spread(F,32); up=1+deg-gam
          r=up/low if low else 9e9
          best=r if best is None else min(best,r)
        rows.append((a,typ,d,h,round(best,3)))
bad=[r for r in rows if r[4]<1]
print('cases',len(rows),'contradictions',len(bad))
for r in rows:
  if r[0] in (8,20,60): print(r)
