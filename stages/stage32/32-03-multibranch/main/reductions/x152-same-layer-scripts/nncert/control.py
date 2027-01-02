# Positive/negative controls for nncert.run_layer.
#  (a) g' = f with ALL labels moved by delta=-z  -> exact delta-relation, must pass (no inconclusive).
#  (b) g' = f with labels of about half the points moved by -z -> a "mixed" mu (id for half, -z for half);
#      per-delta counts ~ n+2 < 2n+1: a genuine (N_n)' violation of the planted data; must be flagged.
#  (c) g' = f with the point set moved by a random Mobius map (same labels) -> must pass with delta = id.
import sys, numpy as np
sys.path.insert(0,'/tmp/gg2/fork_nncert')
from nncert import run_layer, V4
from loadall import load
rng=np.random.default_rng(1)
n=5; layers=load(n); tt=sorted(layers,key=lambda t:len(layers[t]))[0]; f=layers[tt][0]
z,r,lab=f
def mob(z,r):
    a,b,c,d=rng.normal(size=4)+1j*rng.normal(size=4)
    w=(a*z+b)/(c*z+d); der=np.abs((a*d-b*c)/(c*z+d)**2)
    return w, r*der*1.01+1e-14   # generous radius (control only)
ga=(z.copy(),r.copy(),V4[1][lab])
half=np.arange(len(z))%2==0
lb=lab.copy(); lb[half]=V4[1][lab[half]]; gb=(z.copy(),r.copy(),lb)
wz,wr=mob(z,r); gc=(wz,wr,lab.copy())
for name,g in (('a all -z',ga),('b half -z',gb),('c mobius',gc)):
    st,inc=run_layer([f,g],n,1e-7,print)
    print(name, 'big',st['big'],'incon',st['incon'], inc[:2])
# (d) a genuine planted violation: per-point relabel by delta_v chosen so that every delta in V4 is consistent
#     with at most 2n-1 < 2n+1 of the 2n+4 pairs (so (N_n)' fails for the planted pair); must be flagged.
for trial in range(2000):
    dv=rng.integers(0,4,size=len(z)); ld=np.array([V4[dv[i]][lab[i]] for i in range(len(z))])
    cons=[int((V4[d][lab]==ld).sum()) for d in range(4)]
    if max(cons)<=2*n-1: break
print('planted per-delta consistency',cons)
st,inc=run_layer([f,(z.copy(),r.copy(),ld)],n,1e-7,print)
print('d planted violation','big',st['big'],'incon',st['incon'],inc[:2])
