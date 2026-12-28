import sys, os, pickle, glob, math
W=sys.argv[1]  # f5work dir
sys.path.insert(0,W+'/c2N')
from exact2d import *
from fractions import Fraction as Fr
n=5
for fn in sorted(glob.glob(W+'/pcjob/out_c1h/inst/*.fail')):
    fails=pickle.load(open(fn,'rb'))
    for k,(c,F) in enumerate(fails):
        A=[[-x for x in g[:n]] for g in c]; b=[g[n] for g in c]
        bd=[]
        for i in range(n):
            e=[Fr(0)]*n; e[i]=Fr(1)
            lo=lp_min(e,A,b); e2=[-x for x in e]; hi=lp_min(e2,A,b)
            bd.append((lo[1] if lo[0]=='opt' else lo[0], -hi[1] if hi[0]=='opt' else hi[0]))
        print(os.path.basename(fn)[:-5],k,len(c),[(str(l),str(h)) for l,h in bd],flush=True)
