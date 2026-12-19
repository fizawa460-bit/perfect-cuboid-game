import sympy as sp
from fractions import Fraction
s,T=sp.symbols('s T')
def load(fn):
    txt=open(fn).read(); body=txt.split('---\n',2)[-1].strip().strip('[]:').strip()
    return sp.Poly(sp.sympify(body.replace('^','**')),s)
def vp(n,p):
    n=abs(int(n)); v=0
    while n!=0 and n%p==0:
        n//=p; v+=1
    return v
def newton_res(poly,ell):
    pts=[(k,vp(poly.nth(k),ell)) for k in range(poly.degree()+1) if poly.nth(k)!=0]
    hull=[]
    for pt in pts:
        while len(hull)>=2 and (hull[-1][1]-hull[-2][1])*(pt[0]-hull[-2][0])>=(pt[1]-hull[-2][1])*(hull[-1][0]-hull[-2][0]):
            hull.pop()
        hull.append(pt)
    out=[]
    for (k0,v0),(k1,v1) in zip(hull,hull[1:]):
        slope=Fraction(v1-v0,k1-k0); den=slope.denominator; terms={}
        for k in range(k0,k1+1):
            c=int(poly.nth(k))
            if c==0: continue
            v=vp(c,ell)
            if v==v0+slope*(k-k0) and (k-k0)%den==0:
                terms[(k-k0)//den]=(c//(ell**v))%ell
        expr=sum(coef*T**e for e,coef in terms.items())
        res=sp.Poly(expr,T,domain=sp.GF(ell))
        out.append((k0,k1,str(slope),str(res.as_expr()),[(sp.Poly(f,T).degree(),e) for f,e in sp.factor_list(res.as_expr(),domain=sp.GF(ell))[1]]))
    return hull,out
for name,fn in [('r1','/tmp/q21/elimu_r1_q_gb.txt'),('r2','/tmp/q21/q21_elimu_r2_q_gb.txt'),('r6','/tmp/q21/q21_elimu_r6_q_gb.txt')]:
    p=load(fn); fl=sp.factor_list(p.as_expr())[1]
    print(name,'elim deg',p.degree(),'factor degrees',[(sp.Poly(f,s).degree(),e) for f,e in fl])
    f21=[f for f,e in fl if sp.Poly(f,s).degree()==21][0]
    hull,out=newton_res(sp.Poly(f21,s),5)
    print(' hull5',hull)
    for o in out: print('  ',o)

print('--- all factors r1 Newton at 5 ---')
p=load('/tmp/q21/elimu_r1_q_gb.txt')
for f,e in sp.factor_list(p.as_expr())[1]:
    hull,out=newton_res(sp.Poly(f,s),5)
    print('factor deg',sp.Poly(f,s).degree(),'exp',e,'hull',hull,out)
