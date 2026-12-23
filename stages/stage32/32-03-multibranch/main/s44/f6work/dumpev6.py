import pickle,sys
from math import lcm
from fractions import Fraction as Fr
D=pickle.load(open(sys.argv[1],'rb')); NX=int(sys.argv[2])
out=[str(len(D))]
for o in D:
    nf=len(o['free'])
    need={e:(2 if e in o['ge2'] else 1) for e,_,_ in o['ys']}
    nk=[2 if f in o['ge2'] else 1 for f in o['free']]
    line=[o['g'],1 if o['kind']=='START' else 0,o['w'],nf]+nk+[len(o['cons'])]
    for c in o['cons']:
        d=lcm(*[Fr(x).denominator for x in c]); line+= [int(Fr(x)*d) for x in c]
    line.append(len(o['ys']))
    for e,f,cf in o['ys']:
        allc=list(f)+list(cf); d=lcm(*[Fr(x).denominator for x in allc])
        line+=[d,need[e]]+[int(Fr(x)*d) for x in f]+[int(Fr(x)*d) for x in cf]
    out.append(' '.join(map(str,line)))
open(sys.argv[3],'w').write('\n'.join(out)+'\n')
