import math
pi=math.pi; L=math.acosh(1+math.sqrt(2)); Rc=math.acosh(1/(math.tan(pi/8)*math.tan(pi/3)))
def face(rg): return 2*math.asinh(math.sin(pi/3)*math.sinh(rg-Rc))
def c0lens(rg): return math.asinh(math.sin(pi/8)*math.sinh(rg))
def edge(rg): return 2*(rg-L/2)
def vertex(eps):  # largest admissible vertex-circle radius check: rho_v=1.224-rho_e, rho_e=eps/2 (strict)
    h=2*math.acosh(math.cosh(L/2)*math.cosh(math.acosh(math.cosh(Rc)/math.cosh(L/2)))) # altitude*... vertex->opposite midpoint
    return h
def eps0(rg,safety=0.999): return safety*min(face(rg),c0lens(rg),edge(rg),0.6)
if __name__=='__main__':
    for rg in [1.0,1.05,1.1,1.12,1.14,1.15,1.152,1.16,1.18,1.2,1.25]:
        print("%.3f face %.4f c0lens %.4f edge %.4f -> eps0 %.4f"%(rg,face(rg),c0lens(rg),edge(rg),eps0(rg)))
