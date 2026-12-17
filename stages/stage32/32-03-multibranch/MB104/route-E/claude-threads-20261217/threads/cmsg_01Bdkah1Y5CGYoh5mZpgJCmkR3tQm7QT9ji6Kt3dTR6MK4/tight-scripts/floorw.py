# Graded floor weights [new].  A floor vertex b (depth T - t, 0 < t <= l) adjacent to Omega_r (or to a seedless candidate
# component at the start) has, by the gap lemma applied to the nearest DEFECT (same computation as for the nearest P-anchor),
# >= n consecutive star positions of depth < T when t > tau_n (tau_2 = 0, so always >= 2).  Cone b: run counted in its
# 4-star (lift to the orbifold double cover).  Weights with the SAME rational discharging vector p as verify_y.py,
# over ALL configurations (b smooth or cone, cones allowed in H).  Output: K^fl_n (n = 2..7), exact.
import json
from fractions import Fraction as Fr
from verify_y import weight
C=json.load(open('confsRun.json'))
def floor_weights():
    best={}
    for deg in ('8','4'):
        for conf,m,_ in C[deg]:
            w=weight(deg,conf)
            for n in range(1,8):
                need = n if deg=='8' else min(n,4)
                if m>=need and (n not in best or w>best[n][0]): best[n]=(w,conf,deg)
    return best
if __name__=='__main__':
    b=floor_weights()
    for n in sorted(b): print("floor class",n,"max weight",b[n][0],"=",float(b[n][0]),"deg",b[n][2],"e.g.",b[n][1])
    # also V-type (smooth b, any H, no gap): class 1 over deg 8 only
    mx=max(weight('8',conf) for conf,m,_ in C['8']); print("smooth b, any config:",mx)
