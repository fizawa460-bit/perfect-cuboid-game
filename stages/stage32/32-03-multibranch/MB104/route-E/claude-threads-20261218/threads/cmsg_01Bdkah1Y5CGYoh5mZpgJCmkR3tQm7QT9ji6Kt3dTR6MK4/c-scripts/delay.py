# Two-level (delay) test: funnel-only erosion bound  A(s+d) - pi n <= sigma_d * L(s),
# sigma_d = max_{u>=0} (2pi + l0 sinh((u-d)^+)) / (l0 cosh u)   [constant-height curves; optimality of these is NOT proved]
# exponential rate kappa admitted by A' <= -A(s+d)/sigma_d :  kappa e^{kappa d} = 1/sigma_d
import math
pi=math.pi; L=math.acosh(1+math.sqrt(2)); l0=2*L; SIG=math.sqrt(1+(2*pi/l0)**2)
def sd(d,n=60000):
    return max((2*pi+l0*math.sinh(max(k*1e-4-d,0)))/(l0*math.cosh(k*1e-4)) for k in range(n))
def kap(s):
    lo,hi=0.0,2.0
    for _ in range(80):
        m=(lo+hi)/2
        if m*math.exp(m*d)<1/s: lo=m
        else: hi=m
    return lo
best=(0,0)
for k in range(1,41):
    d=0.01*k; s=sd(d); kk=kap(s)
    if kk>best[0]: best=(kk,d)
    if k%4==0: print("d=%.2f sigma_d=%.6f sigma e^{-d/sigma}=%.6f kappa=%.6f"%(d,s,SIG*math.exp(-d/SIG),kk))
print("1/sigma=%.6f  best kappa=%.6f at d=%.2f ; gain over 8 levels: %.5f decades"%(1/SIG,best[0],best[1],(best[0]-1/SIG)*8/math.log(10)))
