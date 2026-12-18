import math
pi=math.pi
ELL=math.acosh(1+math.sqrt(2))
d=ELL/2
Rc=math.atanh(math.tanh(d)/math.cos(pi/8))
Rc2=math.acosh(1/(math.tan(pi/8)*math.tan(pi/3)))
def rho(th): return math.atanh(math.tanh(d)/math.cos(th))
def a_s(r,N=200000):
    # 16 half-kites; half kite = 0<=theta<=pi/8 bounded by line perpendicular to edge at midpoint
    h=(pi/8)/N; s=0
    for i in range(N):
        th=(i+0.5)*h
        s+=math.cosh(min(r,rho(th)))-1
    return 16*s*h
print("ELL",ELL,"Rc",Rc,Rc2)
for r in (ELL/2,0.78,0.80,0.82,Rc):
    print(r,a_s(r), 2*pi*(math.cosh(r)-1))
# exact checks
print("2pi q0",2*pi*(math.cosh(d)-1),"2pi/3",2*pi/3)
