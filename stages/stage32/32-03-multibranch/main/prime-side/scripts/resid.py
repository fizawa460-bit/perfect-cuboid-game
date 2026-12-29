import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sys, ast
from symfix import layers, conj_class, ID
from swz2 import bound
p=int(sys.argv[1]); targets=[ast.literal_eval(x) for x in sys.argv[2:]]
for T in targets:
    AT,subs,fix,exact=layers(p,T)
    done=set()
    for S in sorted(subs,key=len):
        if exact[S]<=0 or len(S)==1: continue
        cc=conj_class(S,AT)
        if cc in done: continue
        done.add(cc)
        bigger=fix[S][0]-exact[S]
        bs=[(bound(p,list(d)),len([x for x in d if x!=(1,)*p])) for d,h in fix[S][1]]
        b=max([x[0] for x in bs]+[0])
        print(p,T,'|H|',len(S),'exact',exact[S],'bigger',bigger,'bound2',b,[x[1] for x in bs],'OK' if b>bigger else 'NO',flush=True)
