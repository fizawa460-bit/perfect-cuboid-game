import math
l0=2*math.acosh(1+math.sqrt(2)); C0=1+math.sqrt(2)
def Dmin(l,l2):  # Q>=C0 case
    return math.acosh((C0+math.cosh(l/2)*math.cosh(l2/2))/(math.sinh(l/2)*math.sinh(l2/2)))
def w(l): return 0.5*Dmin(l,l)
if __name__=="__main__":
    print("l0",l0,"w(l0)",w(l0),"Dmin(l0,l0)",Dmin(l0,l0),"std collar",math.asinh(1/math.sinh(l0/2)))
    worst=1e9
    import itertools
    grid=[l0*(1+0.02*i) for i in range(400)]+[l0+0.001*i for i in range(200)]
    for a in grid:
        for b in grid:
            worst=min(worst, Dmin(a,b)-w(a)-w(b))
    print("min Dmin - w - w over grid:",worst)
    # cone-point distance check: C1 gives sinh h >= C0/sinh(l/2)
    print("C1 cone dist at l0:",math.asinh(C0/math.sinh(l0/2)))
