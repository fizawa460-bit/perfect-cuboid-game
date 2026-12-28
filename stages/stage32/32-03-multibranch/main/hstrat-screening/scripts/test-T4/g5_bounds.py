# G1-01 / gate G5: boundary numbers.
# R_l(A_N): minimal degree of a faithful projective rep of A_N over alg. closed field of char l
# (Wagner 1976-77; Kleidman-Liebeck Prop 5.3.7): for N>=9, N-2 if l|N else N-1.
# Small N exceptions: A_8 = GL_4(2) -> R_2(A_8)=4 ; S_8 = O_6^+(2) -> 6.
from math import lgamma, log, factorial
def R(N,l):
    if N==8: return 4 if l==2 else 7
    assert N>=9
    return N-2 if (l and N%l==0) else N-1
def logfact(n): return lgamma(n+1)
def collins_threshold(N, char0):
    # smallest n'>=71 with J(n') >= N!/2, J=(n+1)! (char0, Collins 2007) or (n+2)! (char l, Collins 2008)
    target = logfact(N)-log(2)
    n=71
    while logfact(n+1+(0 if char0 else 1)) < target: n+=1
    return n
cases=[("p=7 168-layers (>=A_168)",168,[2,3,5,7,0]),
       ("p=5 1111 16-orbits (>=A_16)",16,[2,3,5,0]),
       ("p=5 1111 84-orbit -> 42 blocks (A_42 section, presumed)",42,[2,3,7,0]),
       ("p=5 0211 32-orbit -> 16 blocks (presumed)",16,[2,0]),
       ("p=5 0211 8-orbit (>=A_8)",8,[2,3,0])]
for name,N,ls in cases:
    print(name)
    for l in ls:
        print("   char %s: smallest admissible n = R = %d  (=> every n <= %d excluded)"%(l if l else 0, R(N,l), R(N,l)-1))
    if N>=72:
        print("   Jordan route (Collins, n'>=71): char0 n>=%d, char l n>=%d"%(collins_threshold(N,True),collins_threshold(N,False)))
    else:
        print("   Jordan route: Collins (n+1)!/(n+2)! only for n>=71 -> gives nothing; need small-n table")
# N=16 small-n Jordan obstruction example: W(E8)xW(E6) in GL_14(C)
wE8=696729600; wE6=51840
print("A_16 order", factorial(16)//2, " W(E8)xW(E6)/center", wE8*wE6//2, " -> J(14) >= that > |A_16|:", wE8*wE6//2 > factorial(16)//2)
