# totals per n from logs/legs_n.log + logs/analyze_n.log; checks sum 1/|Aut| against Ncon/n! (hurw_ind.py, repo)
import sys,re
sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../../../audits/audit2-scripts'))
from hurw_ind import Ncon
from math import factorial
for n in (6,8,9,10):
    T=dict(cl=0,full=0,imp=0,pu=0); maxdev=0
    for line in open(f'logs/legs_{n}.log'):
        k=tuple(int(c) for c in re.search(r'k=(\d+)',line).group(1))
        d={m.group(1):float(m.group(2)) for m in re.finditer(r'(\w+)=([\d.]+)',line)}
        ref=Ncon(n,tuple(sorted(k,reverse=True)))/factorial(n)
        maxdev=max(maxdev,abs(d['invaut']-ref)/max(ref,1))
        T['cl']+=d['classes']; T['full']+=d['An']+d['Sn']; T['imp']+=d['imprim']; T['pu']+=d['primuncert']
    small=0; full2=0
    for line in open(f'logs/analyze_{n}.log'):
        m=re.match(r'\s+\|Mon\|=(\d+) \((\S+)\).*?: (\d+) classes',line)
        if m:
            if m.group(2)=='small': small+=int(m.group(3))
            else: full2+=int(m.group(3))
    print(f'n={n}: classes={T["cl"]:.0f}  >=A_n={T["full"]+full2:.0f}  imprimitive={T["imp"]:.0f}  primitive-small={small}  (uncert dumped {T["pu"]:.0f}={small+full2})  max rel dev sum1/|Aut| vs Ncon = {maxdev:.1e}')
