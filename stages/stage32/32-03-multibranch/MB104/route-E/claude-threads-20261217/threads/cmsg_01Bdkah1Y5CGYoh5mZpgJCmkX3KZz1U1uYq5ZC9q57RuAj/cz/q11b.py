import subprocess,sys
from concurrent.futures import ThreadPoolExecutor
p=11;m=5
jobs=[(0,2,4,4),(0,4,3,3),(4,4,1,1),(1,2,3,4),(1,3,2,4),(1,3,3,3),(1,4,2,3),(2,2,2,4),(2,2,3,3),(2,3,1,4),(2,3,2,3),(2,4,1,3),(2,4,2,2),(3,3,1,3),(3,3,2,2),(3,4,1,2)]
def run(l):
    k1,km,ki,kmi=l
    a=[str(x) for x in (m,kmi,k1,ki,m,km)]
    try:
        r=subprocess.run(['python3','cz.py',str(p)]+a,capture_output=True,text=True,timeout=5400,env={'MAXN':'700000','PATH':'/usr/bin:/bin'})
        out=r.stdout+r.stderr
    except subprocess.TimeoutExpired: out='timeout'
    lines=[x for x in out.splitlines() if not x.startswith(' cyc')]
    print('label %s | '%(l,)+' | '.join(lines),flush=True)
with ThreadPoolExecutor(4) as ex:
    list(ex.map(run,jobs))
