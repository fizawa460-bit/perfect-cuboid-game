import sys,subprocess
P=2305843009213693951; Q=4611686018427387847
import fast3 as FP, fast3q as FQ
FP.EFILE='E.txt'
def lift(v,M): return v%M
for tok in sys.argv[1:]:
    n,a=map(int,tok.split(':'))
    vp=FP.nV(n,a)%P; vq=FQ.nV(n,a)%Q
    # CRT
    x=(vp+P*((vq-vp)*pow(P,-1,Q)%Q))%(P*Q)
    if x>P*Q//2: x-=P*Q
    print(n,a,x,flush=True)
