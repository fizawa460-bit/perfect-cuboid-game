import json,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from profile import strong
DEC=[(0, 0, 7, 7, 7, 7), (0, 1, 6, 7, 7, 7), (0, 2, 5, 7, 7, 7), (0, 2, 6, 6, 7, 7), (0, 3, 4, 7, 7, 7), (0, 3, 5, 6, 7, 7), (0, 3, 6, 6, 6, 7), (0, 4, 4, 6, 7, 7), (0, 4, 5, 5, 7, 7), (0, 4, 5, 6, 6, 7), (0, 4, 6, 6, 6, 6), (0, 5, 5, 5, 6, 7), (0, 5, 5, 6, 6, 6), (1, 1, 5, 7, 7, 7), (1, 1, 6, 6, 7, 7), (1, 2, 5, 6, 7, 7), (1, 2, 6, 6, 6, 7), (1, 3, 3, 7, 7, 7), (1, 3, 4, 6, 7, 7), (1, 3, 5, 5, 7, 7), (1, 3, 5, 6, 6, 7), (1, 3, 6, 6, 6, 6), (1, 4, 4, 6, 6, 7), (1, 4, 5, 5, 6, 7), (1, 4, 5, 6, 6, 6), (1, 5, 5, 5, 5, 7), (1, 5, 5, 5, 6, 6), (2, 2, 5, 5, 7, 7), (2, 2, 5, 6, 6, 7), (2, 2, 6, 6, 6, 6), (2, 3, 3, 6, 7, 7), (2, 3, 4, 6, 6, 7), (2, 3, 5, 5, 6, 7), (2, 3, 5, 6, 6, 6), (2, 4, 4, 6, 6, 6), (2, 4, 5, 5, 5, 7), (2, 4, 5, 5, 6, 6), (2, 5, 5, 5, 5, 6), (3, 3, 3, 5, 7, 7), (3, 3, 3, 6, 6, 7), (3, 3, 4, 4, 7, 7), (3, 3, 4, 5, 6, 7), (3, 3, 4, 6, 6, 6), (3, 3, 5, 5, 5, 7), (3, 3, 5, 5, 6, 6), (3, 4, 4, 4, 6, 7), (3, 4, 4, 5, 6, 6), (3, 4, 5, 5, 5, 6), (3, 5, 5, 5, 5, 5), (4, 4, 4, 4, 6, 6), (4, 4, 5, 5, 5, 5)]
DEC=set(DEC)
import os; os.chdir(os.path.dirname(os.path.abspath(__file__)))
J=json.load(open('pairs15.json')); P=json.load(open('profiles15.json'))
pairs={(tuple(A),tuple(B)) for A,B in J['pairs']['row3 (1,1) d4']}
from collections import Counter
c=Counter()
for A,B in pairs:
    d='dec' if tuple(sorted(A)) in DEC else 'prim'
    s='sym' if strong(P[str(A)])!=strong(P[str(B)]) else 'resid'
    c[(d,s)]+=1
print(dict(c))
for A,B in [((0,3,4,7,7,7),(0,4,3,7,7,7)),((0,6,1,7,7,7),(0,7,1,6,7,7)),((2,2,3,7,7,7),(2,3,2,7,7,7)),((1,4,2,7,7,7),(1,7,2,4,7,7)),((0,5,3,6,7,7),(0,6,3,5,7,7)),((1,3,4,6,7,7),(1,4,3,6,7,7)),((1,5,2,6,7,7),(1,6,2,5,7,7))]:
    print(A,B,'dec' if tuple(sorted(A)) in DEC else 'prim')
print('sym-killed prim pairs:',[ (''.join(map(str,A)),''.join(map(str,B))) for A,B in sorted(pairs) if tuple(sorted(A)) not in DEC and strong(P[str(A)])!=strong(P[str(B)])])
