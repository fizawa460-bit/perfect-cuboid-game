import math,sys
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from gap import tau, l
T={n:tau(n,5.0) for n in range(3,8)}; T[2]=0.0; T[8]=l
K={n:Fr for n,Fr in zip(range(2,8),[2.8,2.4,2.0,1.6,1.2,0.8])}
phi=lambda lam: sum(K[n]*(math.exp(lam*T[n+1])-math.exp(lam*T[n])) for n in range(2,8))
lo,hi=0,3
for _ in range(100):
    m=(lo+hi)/2
    if phi(m)<=1: lo=m
    else: hi=m
print("lambda",lo,"phi",phi(lo))
# constant-K sanity: K const=10 -> log(1.1)/l
Kc={n:10 for n in range(2,8)}
ph=lambda lam: sum(Kc[n]*(math.exp(lam*T[n+1])-math.exp(lam*T[n])) for n in range(2,8))
lo2,hi2=0,3
for _ in range(100):
    m=(lo2+hi2)/2
    if ph(m)<=1: lo2=m
    else: hi2=m
print("const K=10:",lo2,math.log(1.1)/l)
# brute-force adversary: discrete grid, worst nonincreasing y satisfying (1+A)y(r)<=sum a_n y(r - tau_{n+1}) (exact taus via interpolation not needed:
# use grid fine and thresholds rounded DOWN (optimistic for adversary? no) -> just compare with envelope
lam=lo; A=K[2]; a={n:K[n]-(K[n+1] if n<7 else 0) for n in range(2,8)}
d=0.001; N=int(30/d); n0=int(math.ceil(l/d)); u=[1.0]*(N+1)
st=[(int(math.floor(T[n+1]/d)),a[n]) for n in range(2,8)]   # rounding DOWN = adversary gets larger u? (u nonincreasing => u(s-k d) smaller when k larger)
for i in range(n0,N+1): u[i]=min(u[i-1],sum(aa*u[i-k] for k,aa in st)/(1+A))
mx=max(u[i]/math.exp(-lam*(i*d-l)) for i in range(n0,N+1))
print("max u/envelope (round-down thresholds, more adversarial):",mx)
