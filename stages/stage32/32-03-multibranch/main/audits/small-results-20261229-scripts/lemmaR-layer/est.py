# Estimate the number of covers (tuples / n!) for the quotient data of type T=(2,2,4,4,6,6), p=13.
# usage: gcc -O2 -o nc nc.c && gcc -O2 -o nc3 nc3.c && python3 -I est.py
import math,subprocess,sys,os
from collections import Counter
here=os.path.dirname(os.path.abspath(__file__))
def cs(t,n=13):
    c=Counter(t);d=1
    for L,m in c.items(): d*=L**m*math.factorial(m)
    return math.factorial(n)//d
def run(prog,ts,tr):
    o=subprocess.run([os.path.join(here,prog)]+[','.join(map(str,t)) for t in ts]+[str(tr)],capture_output=True,text=True).stdout.split()
    k=int(o[-1]); m=1
    for t in ts[:-1]: m*=cs(t)
    est=k/tr*m/math.factorial(13)
    return k,round(est,1),round(est/math.sqrt(max(k,1)),1)
T=20000000
print('Fix(-w)   quotient (4,2^4,1),(4,2^4,1),(2^4,1^5),(2^6,1):',run('nc',[(4,2,2,2,2,1),(4,2,2,2,2,1),(2,2,2,2,1,1,1,1,1),(2,2,2,2,2,2,1)],T))
print('Fix(1/w)  quotient (4,4,2,2,1)x2,(2^2,1^9),(2^6,1):',run('nc',[(4,4,2,2,1),(4,4,2,2,1),(2,2,1,1,1,1,1,1,1,1,1),(2,2,2,2,2,2,1)],T))
print('Fix(-1/w) quotient (4,4,4,1)x2,(2^2,1^9),(2^4,1^5):',run('nc',[(4,4,4,1),(4,4,4,1),(2,2,1,1,1,1,1,1,1,1,1),(2,2,2,2,1,1,1,1,1)],T))
print('Fix(V4)   quotient (4,2^4,1),(4,4,2,2,1),(4,4,4,1):',run('nc3',[(4,2,2,2,2,1),(4,4,2,2,1),(4,4,4,1)],T))
