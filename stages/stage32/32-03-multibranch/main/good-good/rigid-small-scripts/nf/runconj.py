# Run the C ping-pong certificate (certify_v2.search) on Galois-conjugate embeddings exported from Wolfram (galcx.wl/conjs).
import sys,os,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from certify_v2 import search
L=int(os.environ.get('L','5')); MAXT=int(os.environ.get('MAXT','11')); TR=int(os.environ.get('TR','8')); G=int(os.environ.get('G','20'))
for fn in sys.argv[1:]:
    name=None; k=0
    for line in open(fn):
        line=line.strip()
        if not line: continue
        if line.startswith('#'): name=line[2:]; k=0; continue
        k+=1
        if line=='REAL': print(name,k,'real embedding',flush=True); continue
        v=[float(x) for x in line.split()]
        z=[complex(v[2*i],v[2*i+1]) for i in range(9)]
        U=np.array(z).reshape(3,3)   # rows = u_x,u_y,u_z
        O=U.T
        err=max(abs(sum(O[:,j]**2)-1) for j in range(3))
        r=search(O,L,MAXT,TR,G)
        print(name,k,'err=%.1e'%err,r,flush=True)
