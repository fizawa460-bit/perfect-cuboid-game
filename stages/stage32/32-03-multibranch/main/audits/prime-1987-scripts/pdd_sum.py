# Check the algebraic step of Lemma P'': (1/l) sum_j (-1)^(l-j) C(l,j) C(l+j,f) C(l+j+b-1,b) = p F(C_b) F(C_c),
# with p = 2b+f, l = p-b-c, F(C_k) = (p-k-1)!/(k!(p-2k)!), over a wide range (exact integers).
from math import comb, factorial
from fractions import Fraction
bad=0; tot=0
for b in range(1,16):
    for f in range(0,31):
        p=2*b+f
        for c in range(1,p//2+1):
            if b+c>p-2: continue
            l=p-b-c
            S=Fraction(sum((-1)**(l-j)*comb(l,j)*comb(l+j,f)*comb(l+j+b-1,b) for j in range(l+1)),l)
            Fk=lambda k: Fraction(factorial(p-k-1),factorial(k)*factorial(p-2*k))
            tot+=1
            if S!=p*Fk(b)*Fk(c): bad+=1; print('MISMATCH',b,c,f,S,p*Fk(b)*Fk(c))
print('checked',tot,'mismatch',bad)
