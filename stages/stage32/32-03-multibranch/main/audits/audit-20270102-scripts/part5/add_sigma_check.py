# Audit patch: make sym2.py (and sym3.py, same code) also check that the label map sigma induced by h is one of the
# 24 octahedral rotations of B = {0, inf, 1, -1, i, -i}. Without this check F''' = sigma^{-1} o F o h o k^{-1} need not
# be a rational map, and "F''' solves the same square system" is not justified.
# usage: python3 add_sigma_check.py sym2.py sym2chk.py
import sys
s=open(sys.argv[1]).read()
add='''
import numpy as _np
_Bval=[0,None,1,-1,1j,-1j]   # label -> value (None = inf), same order as Bh
def _mobvals(p,q):
    def M(a):
        def col(z): return _np.array([z,1],complex) if z is not None else _np.array([1,0],complex)
        A=_np.array([col(z) for z in a]).T
        lam=_np.linalg.solve(A[:,:2],A[:,2]); T=A[:,:2]*lam
        return _np.linalg.inv(T)
    return _np.linalg.inv(M(q))@M(p)
def _is_rot(sig):
    labs=sorted(sig)
    if sorted(sig.values())!=list(range(6)): return False
    N=_mobvals([_Bval[a] for a in labs[:3]],[_Bval[sig[a]] for a in labs[:3]])
    for a in labs[3:]:
        z=_Bval[a]; v=N@(_np.array([z,1],complex) if z is not None else _np.array([1,0],complex))
        t=_Bval[sig[a]]
        if t is None:
            if abs(v[1])>1e-9*abs(v[0]): return False
        else:
            if abs(v[1])<1e-12 or abs(v[0]/v[1]-t)>1e-9: return False
    return True
SIGSTAT=[0,0]
'''
s=s.replace("Bv=[(0,1)",add+"\nBv=[(0,1)",1)
s=s.replace("                key=tuple(perm) if okp else None",
"                if okp:\n                    SIGSTAT[0]+=1\n                    if not _is_rot(sig): SIGSTAT[1]+=1; okp=False\n                key=tuple(perm) if okp else None",1)
s=s.replace("print(stats); print('bad',bad[:10],len(bad))","print(stats); print('bad',bad[:10],len(bad)); print('sigma checked',SIGSTAT[0],'non-rotation',SIGSTAT[1])")
assert 'SIGSTAT[0]+=1' in s and "'sigma checked'" in s
open(sys.argv[2],'w').write(s)
