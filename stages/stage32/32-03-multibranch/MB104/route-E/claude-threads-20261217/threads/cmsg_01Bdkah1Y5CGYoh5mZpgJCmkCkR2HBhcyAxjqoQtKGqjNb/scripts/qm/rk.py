import pickle,sys
from fractions import Fraction as Fr
exec(open('prove.py').read().split("data={}")[0].replace("W=int(sys.argv[1]); L=int(sys.argv[2])","W=int(sys.argv[1]); L=0"))
import random
P=1000003
def rankmod(rows):
    rows=[[int(x.numerator*pow(x.denominator,P-2,P))%P for x in r] for r in rows]
    r=0;nc=len(rows[0])
    for c in range(nc):
        p=next((i for i in range(r,len(rows)) if rows[i][c]),None)
        if p is None: continue
        rows[r],rows[p]=rows[p],rows[r];inv=pow(rows[r][c],P-2,P)
        rows[r]=[x*inv%P for x in rows[r]]
        for i in range(len(rows)):
            if i!=r and rows[i][c]:
                f=rows[i][c];rows[i]=[(x-f*y)%P for x,y in zip(rows[i],rows[r])]
        r+=1
    return r
for L in [117,118,120,122,124,126,128,130,134,140,150]:
    print(L,rankmod([[b[n] for b in basis] for n in range(L)]),flush=True)
