from octo import *
from fractions import Fraction as Fr
# all j-sequences with m<=4 (j>=2) up to L=24, test closure
def seqs(L,m):
    # distribute m extra among L positions
    for comb in itertools.combinations_with_replacement(range(L),m):
        js=[2]*L
        for c in comb: js[c]+=1
        if max(js)<=7: yield js
res={}
for L in range(2,25):
    for m in range(0,5):
        S=set()
        for js in seqs(L,m):
            if closes(js): S.add(canon(js))
        if S: res[(L,m)]=sorted(S)
for k,v in sorted(res.items()):
    print(k, "Q/L=",Fr(6+k[0]-k[1],k[0]), v if len(v)<6 else (len(v),v[:5]))
# closed 3-walks (inner) k in 2..7
print("closed 3-walks:",sorted(set(canon(list(k)) for k in itertools.product(range(2,8),repeat=3) if closes(list(k)))))
print("closed 2-walks:",sorted(set(canon(list(k)) for k in itertools.product(range(2,9),repeat=2) if closes([x%8 for x in k]))))
