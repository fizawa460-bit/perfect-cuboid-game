# own gap-lemma check: b at origin, 8 nbrs at dist l, angles k*45deg; anchor p at dist R, direction th; r=R+t.
import math
l=math.acosh(1+math.sqrt(2)); sl=math.sinh(l); cl=math.cosh(l)
def cpsi(t,R): return (math.cosh(R)*cl-math.cosh(R+t))/(math.sinh(R)*sl)
def tau(n,R):
    tgt=math.cos(math.radians(22.5*n)); lo,hi=0.0,l
    if cpsi(0,R)<tgt: return 0.0
    for _ in range(200):
        m=(lo+hi)/2
        if cpsi(m,R)<tgt: hi=m
        else: lo=m
    return hi
print("R_min for psi*>45 at t=0: coth R < ", math.cos(math.pi/4)/math.tanh(l/2), "-> R>",math.atanh(math.tanh(l/2)/math.cos(math.pi/4)))
for R in (5,6,10,50):
    print(R,[round(tau(n,R),4) for n in range(3,8)])
T5={n:tau(n,5.0) for n in range(3,8)}
def run(t,R,th):
    out=[]
    for k in range(8):
        a=k*math.pi/4-th
        ch=math.cosh(R)*cl-math.sinh(R)*sl*math.cos(a)
        out.append(ch<math.cosh(R+t))
    best=0
    for i in range(8):
        k=0
        while k<8 and out[(i+k)%8]: k+=1
        best=max(best,k)
    return best
bad=0;worst={}
for R in (5.0,5.001,5.5,7,10,20,45):
  for it in range(721):
    th=it*math.pi/4/720   # by symmetry th in [0,45deg]
    for jt in range(1,1201):
        t=jt*l/1200
        n=max([2]+[m for m in range(3,8) if t>T5[m]])
        rr=run(t,R,th)
        if rr<n: bad+=1
        worst[n]=min(worst.get(n,9),rr)
print("violations",bad,worst)
# sharpness at R=5: just below tau_n with th at worst angle (arc centered between) run n-1
for n in range(3,8):
    t=T5[n]-1e-6; th=(math.pi/8 if n%2==0 else 0)  # worst placement
    print(n, run(t,5.0,th), run(T5[n]+1e-6,5.0,th), run(t,5.0,math.pi/8-th))
