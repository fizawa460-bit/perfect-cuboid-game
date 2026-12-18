"""Case table at s=1.6 (lower bounds x0.995) for sub-diamond.md."""
import itertools
from discharge import data
import discharge3 as D
s=1.6; T,p=data(s); g=1.78597
print("types (min avg):",{k:round(min(R/len(S) for S,R in d.items()),4) for k,d in T.items()})
print("tau1 %.4f tau2 %.4f tau_end %.4f"%(D.tau_1(T,g),D.tau_2(T,g),D.tau_end(T,g)))
for q,pay,lab in D.configs(T,g):
    v=min((p[q+(S,)]+pay)/len(S) for k in range(1,5) for S in itertools.combinations(range(4),k))
    print("%-34s %s  RD=%.4f  pay=%.4f  avg=%.4f"%(lab,q,p[q+((0,1,2,3),)]/4,pay,v))
