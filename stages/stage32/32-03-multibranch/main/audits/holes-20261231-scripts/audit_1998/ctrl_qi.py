# Positive control for the Q(i) test (missing in controls.py): genus-2 curve y^2=(x^2-1)(x^2-2)(x^2-3).
# E1: v^2=(u-1)(u-2)(u-3) (u=x^2) has j=1728 (roots equally spaced). In chart s=1/x, om1 = s ds/y is the
# pullback from E2 (w=1/x^2); its complement is E1 => expect comp_CM True (D=1). Swapped => expect False.
import numpy as np, sys
sys.path.insert(0,'/tmp/hole/audit_1998')
import periods as PE
a=np.array([1.,2.,3.])
R1,R2=0.3137+0.2718j,-0.5772+1.4142j
mob=lambda z:(z-R1)/(z-R2)
# chart s=1/x then generic Mobius (keeps forms of type (s-d)ds/y up to the om1 line)
S=np.concatenate([1/np.sqrt(a),-1/np.sqrt(a)]).astype(complex)
W=np.array([mob(z) for z in S]); d=mob(0.0)
print('om1 from E2, complement E1 (j=1728): comp_CM =',PE.complement_test(W,d,D=1)['comp_CM'])
X=np.concatenate([np.sqrt(a),-np.sqrt(a)]).astype(complex)
W=np.array([mob(z) for z in X]); d=mob(0.0)
r=PE.complement_test(W,d,D=1); print('om1 from E1, complement E2 (generic): comp_CM =',r['comp_CM'],'om1 lattice in Q(i):',r['om1_CM_Qi'])
