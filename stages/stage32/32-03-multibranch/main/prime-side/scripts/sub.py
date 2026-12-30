# Remaining layers: bad(exact S) >= LB(bad in Fix S) - UB(bad among legs with larger stabiliser);
# UB uses the exact Wewers-count B for 3-point quotient placements (good quotient => good leg), else the leg count.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import ast
from symfix import layers, conj_class, ID
from wewall import bound, norm
from wew import B_exact
from hur import Trans
def ubfix(p,plac):
    u=0; parts=[]
    for d,h in plac:
        dd=[norm(x) for x in d if norm(x)!=(1,)*p]
        if len(dd)==3 and not any(p in x for x in dd):
            b=int(B_exact(p,tuple(dd))); u+=b; parts.append(('B',b,h))
        else:
            u+=h; parts.append(('all',h,h))
    return u,parts
p=int(sys.argv[1]); want=[]
for line in open(sys.argv[2]):
    if line.startswith('(') and 'NO' in line:
        want.append((ast.literal_eval(line.split(' |H|')[0]),int(line.split('|H| ')[1].split()[0]),int(line.split('exact ')[1].split()[0])))
for T,hs,ex in want:
    AT,subs,fix,exact=layers(p,T)
    for S in subs:
        if len(S)!=hs or exact[S]!=ex: continue
        lb=max(bound(p,list(d),None) for d,h in fix[S][1])
        over=[K for K in subs if K>S and fix[K][0]>0]
        minimal=[K for K in over if not any(S<K2<K for K2 in over)]
        ub=0; det=[]
        for K in minimal:
            u,parts=ubfix(p,fix[K][1]); ub+=u; det.append((len(K),fix[K][0],u))
        print(T,'|H|',hs,'exact',ex,'bigger',fix[S][0]-ex,'LB',lb,'UB(bad bigger)',ub,'minimal overgroups (|K|,fix,UBbad)',det,'OK' if lb>ub else 'NO',flush=True)
        break
