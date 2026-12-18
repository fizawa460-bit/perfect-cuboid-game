# Independent check of h(t), h_sym(t), e(t) on the octagonal star (own code).
import math
pi=math.pi
ell=math.acosh(1+math.sqrt(2)); th2=math.tanh(ell/2)
def rmax(th):
    # kite of the centre vertex inside triangle sector [k pi/4,(k+1)pi/4]: bounded by bisectors with both triangle vertices
    k=math.floor(th/(pi/4)); a=th-k*pi/4
    return min(math.atanh(th2/math.cos(a)), math.atanh(th2/math.cos(pi/4-a)))
def share(t,lo,hi,N=400000):
    A=math.cosh(ell); s=math.sinh(ell); tot=0.0; d=(hi-lo)/N
    for i in range(N):
        th=lo+(i+0.5)*d; B=s*math.cos(th); m=math.sqrt(A*A-B*B); r0=math.atanh(B/A)
        R=rmax(th)
        if math.cosh(t)<=m: continue
        w=math.acosh(math.cosh(t)/m); a=max(0.0,r0-w); b=min(R,r0+w)
        if b>a: tot+=(math.cosh(b)-math.cosh(a))*d
    return tot
def brute(t,lo,hi,N=1500,M=600):
    # brute force: area element sinh r dr dth, membership by direct distance formula
    A=math.cosh(ell); s=math.sinh(ell); tot=0.0; dth=(hi-lo)/N
    for i in range(N):
        th=lo+(i+0.5)*dth; R=rmax(th); dr=R/M
        for j in range(M):
            r=(j+0.5)*dr
            if A*math.cosh(r)-s*math.sinh(r)*math.cos(th)<math.cosh(t): tot+=math.sinh(r)*dr*dth
    return tot
if __name__=='__main__':
    print("kites total (half) check:",share(50,-pi/2,pi/2),pi/3)
    for t in (1.8,1.9,2.0):
        h=share(t,-5*pi/8,3*pi/8); hs=share(t,-pi/2,pi/2); own=pi/3
        print("t=%.2f h=%.6f h_sym=%.6f e=%.6f  brute h=%.5f hs=%.5f"%(t,h,hs,own+4*h-pi,brute(t,-5*pi/8,3*pi/8),brute(t,-pi/2,pi/2)))
    # farthest kite point of the half-star from p0
    A=math.cosh(ell); s=math.sinh(ell); mx=0
    for i in range(20001):
        th=-pi/2+pi*i/20000; R=rmax(th)
        mx=max(mx,math.acosh(A*math.cosh(R)-s*math.sinh(R)*math.cos(th)))
    print("max dist from p0 over half-star [-pi/2,pi/2]:",mx)
