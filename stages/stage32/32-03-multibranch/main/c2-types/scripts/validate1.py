# validate criterion D on one multiset (args: n d1..d6)
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from decomp import decompositions
from blocks import blocks as _b
n=int(sys.argv[1]); D=tuple(map(int,sys.argv[2:8]))
out=subprocess.run([os.path.join(os.path.dirname(os.path.abspath(__file__)),"hur"),str(n)]+[str(x) for x in D],env=dict(os.environ,DUMP="1"),capture_output=True,text=True).stdout.split('\n')
F=0; imp=0
for line in out:
    if not line.startswith('T'): continue
    g=[[int(c) for c in w] for w in line.split()[1:]]
    F+=1
    if _b(g,n): imp+=1
pred=bool(decompositions(n,D))
print(D,"fiber",F,"imprimitive",imp,"criterionD",pred,"" if pred==(imp>0) else "MISMATCH",flush=True)
