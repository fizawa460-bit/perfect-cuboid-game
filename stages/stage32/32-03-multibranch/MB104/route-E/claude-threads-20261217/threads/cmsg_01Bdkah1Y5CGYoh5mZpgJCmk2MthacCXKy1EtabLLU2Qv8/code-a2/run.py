import sys
sys.path.insert(0,'/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkMNJdaw6r4CjNTWZu4Lpgjm/s44')
from fastN import s_alt,s_adj
import time
which=sys.argv[1]
for d in map(int,sys.argv[2:]):
    m=(d-1)//2; a=2; r=m-2; t=time.time()
    v=s_alt(d,a,r) if which=='alt' else s_adj(d,a,r)
    print(d,v,round(time.time()-t),flush=True)
