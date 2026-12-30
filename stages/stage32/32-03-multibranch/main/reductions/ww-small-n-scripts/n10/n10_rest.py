# Row 2, n=10 (p=7): arithmetic checks for the last 6 configurations (WW-SMALL-N-20261229.md §5).
# leg1 deg 9 (sum k=16, simple 22, deficit 1), leg2 deg 10 (sum k=18, simple 24, deficit 3), coincidences needed 21.
p=7; K1=16; S1=22; need=21
# Common step (Z1 = leg-1 main on a leg-2 side): 5 or 6 clean B-directions at Z1, s=1 forced (s=3 needs 2 deficits).
for nB in (6,5):
    print('Z1: B-directions',nB,'-> leg-1 doubles there',3*nB,'(<=16?)',3*nB<=K1)
# Stars C,D (Z1 leg-2 deg2 side, Z2 leg-1 deg1 side, X=(1,1)) and E,F (Z1 leg-2 deg1, Z2 leg-1 deg1, X=(1,2)):
# leg-1 simple: Z1 outer 5, R_sigma 9-2*1=7, Z2 outer 5, X outer 5
print('stars: leg-1 simple total',5+7+5+5,'(=22)')
for name,m2Z1,eX in (('C,D',2,(1,1)),('E,F',1,(1,2))):
    csig=m2Z1+1+sum(eX)          # ord at Z1 = m2(Z1), at Z2 = 1, at X <= e1(X)+e2(X)
    tot=5+5+5+csig
    print('star',name,'c_sigma <=',csig,' total <=',tot,' contradiction',tot<need)
# Type A: leg-1 Z2 (deg2 side, m=2 forced) has 2e+2+m = 8 simple outer points in 8 directions; leg-2 (main at Z2) has <=6 B-directions
print('A: unmatched leg-1 >=',8-6,'> 1')
# Type B: m_u1 odd in {1,3,5}, D = m_u1+2; tame D<7 -> D-1 critical points in d_phi; D=7 -> RH equality forces a_8 != 0.
for m in (1,3,5):
    D=m+2; print('B: m_u1=',m,'D=',D,'tame' if D%p else 'wild', ('crit pts >= %d'%(D-1)) if D%p else 'see below')
# D=7: psi(t) = c t^7 /((t-a)^5 (t-b)^2) over F_7 (separable, ramification (7,5,2) and nothing else iff RH equality).
def series(a,b,N=10):
    # Taylor coefficients at t=0 of 1/((t-a)^5 (t-b)^2) mod 7
    inv=lambda x: pow(x,5,7)
    # 1/(t-a) = -1/a * sum (t/a)^k
    def geo(a):
        return [(-inv(a)*pow(inv(a),k,7))%7 for k in range(N)]
    def mul(u,v): return [sum(u[i]*v[k-i] for i in range(k+1))%7 for k in range(N)]
    s=[1]+[0]*(N-1)
    for _ in range(5): s=mul(s,geo(a))
    for _ in range(2): s=mul(s,geo(b))
    return s
bad=0; cnt=0
for a in range(1,7):
    for b in range(1,7):
        if a==b: continue
        s=series(a,b)
        psi=[0]*7+s[:3]          # coefficients of t^7, t^8, t^9
        a7,a8=psi[7],psi[8]
        cnt+=1
        if a7==0 or a8==0: bad+=1
print('D=7 check over F_7: pairs',cnt,' with a_8 = 0:',bad,' (a_8 != 0 -> 7 critical points of f1 in d_phi)')
