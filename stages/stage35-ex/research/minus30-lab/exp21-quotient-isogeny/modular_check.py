from cypari2 import Pari
p = Pari()

jA = "16*(t^4-2*t^3+2*t^2+2*t+1)^3*(t^4+2*t^3+2*t^2-2*t+1)^3/(t^4*(t-1)^4*(t+1)^4*(t^2+1)^4)"
jB = "64*(t^4+3)^3*(3*t^4+1)^3/((t-1)^4*(t+1)^4*(t^2+1)^4*(t^4+1)^2)"
jC = "4*(t^16+60*t^12+134*t^8+60*t^4+1)^3/(t^4*(t-1)^8*(t+1)^8*(t^2+1)^8*(t^4+1)^2)"
J = {'A': jA, 'B': jB, 'C': jC}

levels = [2,3,4,5,6,7,8,9,10,12,13,16,18,25]
pairs = [('A','B'), ('A','C'), ('B','C')]
results = {}
for n in levels:
    p(f"Phi = polmodular({n})")
    for x,y in pairs:
        p(f"Jx = {J[x]}"); p(f"Jy = {J[y]}")
        val = p("subst(subst(Phi, x, Jx), y, Jy)")
        iszero = str(val) == "0"
        results[(n,x,y)] = iszero
        print(f"n={n:2d}  {x} vs {y}: Phi_n(j,j') identically zero: {iszero}", flush=True)
print("any zero:", any(results.values()))
