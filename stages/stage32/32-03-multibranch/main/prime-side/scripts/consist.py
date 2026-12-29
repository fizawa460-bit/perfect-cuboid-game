import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sys
from symfix import layers, ID, mul, inv
from tgen import types
p=int(sys.argv[1]); bad=0; n=0
for T in types(p):
    AT,subs,fix,exact=layers(p,T)
    for S in subs:
        n+=1
        if exact[S]<0: bad+=1; print('NEG',T,len(S),exact[S])
        N=[g for g in AT if frozenset(mul(mul(g,s),inv(g)) for s in S)==S]
        idx=len(N)//len(S)
        if exact[S]%idx: bad+=1; print('DIV',T,len(S),exact[S],idx)
print('p',p,'subgroup checks',n,'problems',bad)
