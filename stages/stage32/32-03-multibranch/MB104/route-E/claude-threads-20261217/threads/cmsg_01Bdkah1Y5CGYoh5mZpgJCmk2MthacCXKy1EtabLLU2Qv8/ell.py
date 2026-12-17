# F_l-rational legs of the two 12-leg layers (0,0,5,5) and (0,5,0,5) at p=11 via order-11 Frobenius-stable lines
p=11
def cnt(l,i,roots):
    # y^2 = prod (x-r)
    n=1
    sq=[0]*l
    for y in range(l): sq[y*y%l]+=1
    for x in range(l):
        v=1
        for r in roots: v=v*(x-r)%l
        n+=sq[v]
    return n
def lines(a,l):
    d=(a*a-4*l)%p
    if d==0: return '1or12'
    return 2 if pow(d,(p-1)//2,p)==1 else 0
def jinv(l,roots):
    e1,e2,e3=roots; lam=(e3-e1)*pow(e2-e1,-1,l)%l
    num=256*pow(lam*lam-lam+1,3,l)%l; den=lam*lam*(lam-1)**2%l
    return num*pow(den,-1,l)%l
out=[]
for l in range(13,400):
    if any(l%q==0 for q in range(2,int(l**.5)+1)) or l%4!=1: continue
    for i in [x for x in range(l) if x*x%l==l-1]:
        A=[0,i,(-i)%l]      # (0,0,5,5): full at i,-i
        Bp=[0,l-1,(-i)%l]   # (0,5,0,5): full at -1,-i
        a1=l+1-cnt(l,i,A); a2=l+1-cnt(l,i,Bp)
        out.append((l,i,lines(a1,l),lines(a2,l)))
for o in out: print(*o)
