import subprocess,sys
from concurrent.futures import ThreadPoolExecutor
p=11;m=5;jobs=[]
for k1 in range(m+1):
 for km in range(k1,m+1):
  for ki in range(m+1):
   kmi=2*m-k1-km-ki
   if ki<=kmi<=m: jobs.append((k1,km,ki,kmi))
def run(l):
    k1,km,ki,kmi=l
    a=[str(x) for x in (m,kmi,k1,ki,m,km)]
    try:
        r=subprocess.run(['python3','cz.py',str(p)]+a,capture_output=True,text=True,timeout=1500,env={'MAXN':'130000','PATH':'/usr/bin:/bin'})
        out=r.stdout+r.stderr
    except subprocess.TimeoutExpired: out='timeout'
    lines=[x for x in out.splitlines() if not x.startswith(' cyc')]
    return 'label %s | '%(l,)+' | '.join(lines)
with ThreadPoolExecutor(4) as ex:
    for res in ex.map(run,jobs):
        print(res,flush=True)
