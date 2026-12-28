# General check behind G1-41: for a family curve C -> P^1 of degree M branched over r points,
# RH gives g = 1 - M + (1/2) sum_i (M - c_i), c_i = #cycles over point i (c_i >= 1).
# r = 3 (Belyi / modular-type family, e.g. the H3 family over the W_b-line {2i,-2i,inf}):
#   g <= 1 - M + (3M - 3)/2 = (M-1)/2 < M/2 = largest orbit to be excluded in a split.
# r >= 4: g can exceed M/2, so the Riemann-Roch ceiling alone does not decide.
for M in (56, 220, 3024, 86064):
    for r in (3,4):
        gmax = 1 - M + (r*(M-1))//2
        print("M=%6d r=%d  g_max=%7d  half-fiber=%6d  ceiling<half? %s"%(M,r,gmax,M//2,gmax < M//2))
# recorded H3-family data (p=7 small comp.): M=56, cycles 14,14,28 -> g=1
M=56; print("H_sym p=7: g =", 1-M+((M-14)+(M-14)+(M-28))//2)
M=220; print("H_sym p=11: g =", 1-M+((M-52)+(M-52)+(M-110))//2)
