import sympy as sp
s=sp.symbols('s')
coeffs=[69522857666015625,-259552001953125000,386279296875000000,-288125244140625000,108854438476562500,-16921580390625000,-126641031250000,54945201875000,31961595318750,3557111457000,257740037664,11693749320,387256020,4349576,57072,-536,1]
# coeffs high to low
f=sum(c*s**(16-i) for i,c in enumerate(coeffs))
print('degree',sp.Poly(f,s).degree())
print('factor over Q:',sp.factor_list(f))
def vp(n,p):
    n=abs(int(n)); v=0
    while n%p==0:
        n//=p; v+=1
    return v
low=list(reversed(coeffs))
for p in [2,3,5]:
    print(f'v{p} coeffs low->high',[(i,vp(c,p)) for i,c in enumerate(low)])
print('leading factor',sp.factorint(coeffs[0]))
# gcd examples: same type, different block
for name,N,e in [('222011-8',8,5),('Q16',16,10),('221111-8',4,3),('Q21',21,12),('Q28',28,16),('012333',168,98),('111333',336,196)]:
    import math; print(name,'N,e,good,gcd',N,e,N-e,math.gcd(e,N-e))
