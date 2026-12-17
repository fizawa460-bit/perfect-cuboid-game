import pickle,sys
from fractions import Fraction as Fr
exec(open('shift.py').read().split("d=asc(P['d'])")[0].replace("P=pickle.load","P0=pickle.load"))
M=pickle.load(open('mix.pkl','rb'))
for name in M:
    a=asc(M[name]); print(name,'max num digits',max(len(str(abs(x.numerator))) for x in a))
    polygon(a,5,name)
    for c in range(1,5): polygon(shift(a,c),5,f'{name}-{c}')
